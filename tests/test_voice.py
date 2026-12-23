"""Tests for the ElevenLabs voice tool against a local fake server (no network, no credits)."""
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

VOICE = Path(__file__).resolve().parents[1] / "skills/11-voice-audio/voiceover-generator/scripts/voice.py"


class FakeElevenLabs(BaseHTTPRequestHandler):
    calls = []

    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        FakeElevenLabs.calls.append(("GET", self.path, self.headers.get("xi-api-key"), b""))
        if self.headers.get("xi-api-key") != "test-key":
            return self._send(401, b'{"detail":"bad key"}', "application/json")
        if self.path.startswith("/v1/voices"):
            body = {"voices": [{"name": "Rachel", "voice_id": "21m00Tcm4TlvDq8ikWAM",
                                "category": "premade", "labels": {"accent": "american"}}]}
            return self._send(200, json.dumps(body).encode(), "application/json")
        if self.path.startswith("/v1/models"):
            body = [{"model_id": "eleven_multilingual_v2", "name": "Multilingual v2",
                     "languages": [{"language_id": "en"}]}]
            return self._send(200, json.dumps(body).encode(), "application/json")
        self._send(404, b"{}", "application/json")

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(n)
        FakeElevenLabs.calls.append(("POST", self.path, self.headers.get("xi-api-key"), body))
        if self.headers.get("xi-api-key") != "test-key":
            return self._send(401, b'{"detail":"bad key"}', "application/json")
        if self.path.startswith("/v1/text-to-speech/"):
            text = json.loads(body)["text"]
            return self._send(200, b"ID3" + text[:5].encode(), "audio/mpeg")
        if self.path.startswith("/v1/speech-to-text"):
            assert b'name="model_id"' in body and b'name="file"' in body
            result = {"text": "Hello there. Hi.", "words": [
                {"text": "Hello", "type": "word", "speaker_id": "speaker_0"},
                {"text": " ", "type": "spacing", "speaker_id": "speaker_0"},
                {"text": "there.", "type": "word", "speaker_id": "speaker_0"},
                {"text": " ", "type": "spacing", "speaker_id": "speaker_0"},
                {"text": "Hi.", "type": "word", "speaker_id": "speaker_1"}]}
            return self._send(200, json.dumps(result).encode(), "application/json")
        self._send(404, b"{}", "application/json")


class VoiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), FakeElevenLabs)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        FakeElevenLabs.calls.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "workspace").mkdir()
        self.env = {**os.environ, "ELEVENLABS_API_KEY": "test-key",
                    "ELEVENLABS_BASE_URL": self.base, "AOS_ROOT": str(self.dir)}
        for k in ("ELEVENLABS_VOICE", "ELEVENLABS_MODEL", "CLAUDE_PROJECT_DIR"):
            self.env.pop(k, None)

    def tearDown(self):
        self.tmp.cleanup()

    def voice(self, *args, ok=True, env=None):
        r = subprocess.run([sys.executable, str(VOICE), *args], capture_output=True,
                           text=True, env=env or self.env, cwd=self.dir)
        if ok and r.returncode:
            self.fail(f"voice {args} failed: {r.stderr}")
        return r

    def test_tts_writes_audio_and_logs(self):
        out = self.dir / "vo.mp3"
        self.voice("tts", "Welcome to the launch.", "--out", str(out))
        self.assertTrue(out.read_bytes().startswith(b"ID3"))
        method, path, key, body = FakeElevenLabs.calls[-1]
        self.assertIn("/v1/text-to-speech/JBFqnCBsd6RMkjVDRZzb", path)
        self.assertIn("output_format=mp3_44100_128", path)
        self.assertEqual(json.loads(body)["model_id"], "eleven_multilingual_v2")
        self.assertIn("voice: tts", (self.dir / "workspace/activity.log").read_text())

    def test_tts_resolves_voice_name_and_cleans_markdown(self):
        script = self.dir / "script.md"
        script.write_text("# Intro\n\n- **Fast** setup\n\nSee [docs](http://x).\n")
        self.voice("tts", "--file", str(script), "--voice", "rachel", "--out",
                   str(self.dir / "a.mp3"), "--model", "eleven_v3", "--speed", "1.1")
        post = [c for c in FakeElevenLabs.calls if c[0] == "POST"][-1]
        self.assertIn("21m00Tcm4TlvDq8ikWAM", post[1])
        sent = json.loads(post[3])
        self.assertNotIn("#", sent["text"])
        self.assertNotIn("**", sent["text"])
        self.assertIn("See docs.", sent["text"])
        self.assertEqual(sent["voice_settings"], {"speed": 1.1})
        self.assertEqual(sent["model_id"], "eleven_v3")

    def test_long_text_is_chunked(self):
        text = " ".join(["This is a sentence that keeps going."] * 200)
        r = self.voice("tts", text, "--out", str(self.dir / "long.mp3"), "--dry-run")
        plan = json.loads(r.stdout)
        self.assertGreater(plan["chunks"], 1)
        self.voice("tts", text, "--out", str(self.dir / "long.mp3"))
        posts = [c for c in FakeElevenLabs.calls if c[0] == "POST"]
        self.assertEqual(len(posts), plan["chunks"])
        self.assertTrue(all(len(json.loads(c[3])["text"]) <= 2500 for c in posts))

    def test_stt_writes_json_and_speaker_text(self):
        audio = self.dir / "call.mp3"
        audio.write_bytes(b"fake audio")
        self.voice("stt", str(audio), "--diarize", "--out", str(self.dir / "call.json"))
        txt = (self.dir / "call.txt").read_text()
        self.assertIn("speaker_0: Hello there.", txt)
        self.assertIn("speaker_1: Hi.", txt)
        body = FakeElevenLabs.calls[-1][3]
        self.assertIn(b"scribe_v2", body)
        self.assertIn(b'name="diarize"', body)

    def test_listings(self):
        self.assertIn("Rachel", self.voice("voices").stdout)
        self.assertIn("eleven_multilingual_v2", self.voice("models").stdout)

    def test_clear_errors(self):
        env = {**self.env}
        env.pop("ELEVENLABS_API_KEY")
        r = self.voice("tts", "hi", "--out", "x.mp3", ok=False, env=env)
        self.assertIn("ELEVENLABS_API_KEY is not set", r.stderr)
        env["ELEVENLABS_API_KEY"] = "wrong"
        r = self.voice("voices", ok=False, env=env)
        self.assertIn("HTTP 401", r.stderr)
        self.assertIn("check your API key", r.stderr)


if __name__ == "__main__":
    unittest.main()
