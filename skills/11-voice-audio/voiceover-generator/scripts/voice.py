#!/usr/bin/env python3
"""voice.py - ElevenLabs voice tool for the agent team (no extra packages needed).

Use it when the ElevenLabs connector (MCP) is not set up, or inside scripts.

  voice.py tts "Hello there" --out hello.mp3            text to speech
  voice.py tts --file script.md --voice Rachel --out vo.mp3
  voice.py stt interview.mp3 --diarize --out call.json   speech to text (writes .json + .txt)
  voice.py voices                                       list voices in your account
  voice.py models                                       list models

Needs ELEVENLABS_API_KEY (get one at elevenlabs.io). For data-residency workspaces
set ELEVENLABS_BASE_URL (for example https://api.eu.residency.elevenlabs.io).
Every call uses ElevenLabs credits; --dry-run shows the request without sending it.
"""
import argparse
import json
import os
import re
import sys
import uuid
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_BASE = "https://api.elevenlabs.io"
DEFAULT_VOICE = "JBFqnCBsd6RMkjVDRZzb"   # a stock ElevenLabs voice used in their docs
DEFAULT_TTS_MODEL = "eleven_multilingual_v2"
DEFAULT_STT_MODEL = "scribe_v2"
DEFAULT_FORMAT = "mp3_44100_128"
CHUNK_CHARS = 2500


def die(msg, code=1):
    print(f"voice: {msg}", file=sys.stderr)
    sys.exit(code)


def base_url():
    return os.environ.get("ELEVENLABS_BASE_URL", DEFAULT_BASE).rstrip("/")


def api_key(dry):
    key = os.environ.get("ELEVENLABS_API_KEY", "")
    if not key and not dry:
        die("ELEVENLABS_API_KEY is not set. Create a key at elevenlabs.io (Developers > API "
            "keys) and export it, or connect the ElevenLabs MCP server instead. "
            "See docs/INTEGRATIONS.md")
    return key


def request(method, path, key, body=None, headers=None, query=None, timeout=300):
    url = base_url() + path
    if query:
        url += "?" + urllib.parse.urlencode(query)
    h = {"xi-api-key": key, **(headers or {})}
    req = urllib.request.Request(url, data=body, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read(), r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="ignore")[:500]
        hint = {401: "check your API key", 402: "out of credits or plan limit",
                422: "invalid input (voice, model or format)", 429: "rate limited, try later"}
        die(f"ElevenLabs returned HTTP {e.code} ({hint.get(e.code, 'see details')}): {detail}")
    except urllib.error.URLError as e:
        die(f"could not reach {base_url()}: {e.reason}")


def log_activity(line):
    root = Path(os.environ.get("AOS_ROOT") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    ws = root / "workspace"
    if ws.exists():
        import datetime as dt
        t = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
        with open(ws / "activity.log", "a") as f:
            f.write(f"{t.replace('+00:00', 'Z')}  voice: {line}\n")


# ------------------------------------------------------------------ text to speech
def split_text(text, limit=CHUNK_CHARS):
    """Split on paragraph, then sentence boundaries so each chunk fits the API limit."""
    text = text.strip()
    if len(text) <= limit:
        return [text] if text else []
    chunks, cur = [], ""
    pieces = []
    for para in re.split(r"\n\s*\n", text):
        if len(para) <= limit:
            pieces.append(para)
        else:
            pieces += re.split(r"(?<=[.!?।])\s+", para)
    for p in pieces:
        p = p.strip()
        if not p:
            continue
        while len(p) > limit:          # a single giant sentence: hard split on a space
            cut = p.rfind(" ", 0, limit)
            cut = cut if cut > 0 else limit
            if cur:
                chunks.append(cur)
                cur = ""
            chunks.append(p[:cut].strip())
            p = p[cut:].strip()
        if cur and len(cur) + 2 + len(p) > limit:
            chunks.append(cur)
            cur = p
        else:
            cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        chunks.append(cur)
    return chunks


def strip_markdown(text):
    """Remove markdown that would be read aloud (headings marks, bullets, links, emphasis)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^\s{0,3}#{1,6}\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"(\*\*|__|\*|_|`)", "", text)
    return text


def resolve_voice(name_or_id, key, dry):
    if re.fullmatch(r"[A-Za-z0-9]{20}", name_or_id) or dry:
        return name_or_id
    data, _ = request("GET", "/v1/voices", key)
    for v in json.loads(data).get("voices", []):
        if v.get("name", "").lower().startswith(name_or_id.lower()):
            return v["voice_id"]
    die(f"no voice named '{name_or_id}'. Run: voice.py voices")


def cmd_tts(a):
    if a.file:
        text = Path(a.file).read_text()
        if a.file.endswith((".md", ".markdown")):
            text = strip_markdown(text)
    else:
        text = a.text if a.text != "-" else sys.stdin.read()
    if not text or not text.strip():
        die("no text given")
    chunks = split_text(text)
    key = api_key(a.dry_run)
    voice_id = resolve_voice(a.voice, key, a.dry_run)
    settings = {}
    for k in ("stability", "similarity_boost", "style", "speed"):
        if getattr(a, k) is not None:
            settings[k] = getattr(a, k)
    out = Path(a.out)
    plan = {"endpoint": f"POST {base_url()}/v1/text-to-speech/{voice_id}",
            "output_format": a.format, "model_id": a.model, "chunks": len(chunks),
            "characters": sum(len(c) for c in chunks), "voice_settings": settings or None,
            "language_code": a.language, "out": str(out)}
    if a.dry_run:
        print(json.dumps(plan, indent=2))
        return
    audio = b""
    for i, chunk in enumerate(chunks, 1):
        body = {"text": chunk, "model_id": a.model}
        if settings:
            body["voice_settings"] = settings
        if a.language:
            body["language_code"] = a.language
        data, ctype = request("POST", f"/v1/text-to-speech/{voice_id}", key,
                              body=json.dumps(body).encode(),
                              headers={"Content-Type": "application/json",
                                       "Accept": "audio/mpeg"},
                              query={"output_format": a.format})
        if "json" in ctype:
            die(f"expected audio, got: {data[:300]!r}")
        audio += data
        if len(chunks) > 1:
            print(f"  chunk {i}/{len(chunks)} done", file=sys.stderr)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(audio)
    log_activity(f"tts {plan['characters']} chars, model {a.model} -> {out}")
    print(f"saved {out} ({len(audio) // 1024} KB, {plan['characters']} characters)")


# ------------------------------------------------------------------ speech to text
def multipart(fields, file_field, file_path):
    boundary = uuid.uuid4().hex
    parts = []
    for k, v in fields.items():
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n"
                     f"{v}\r\n".encode())
    p = Path(file_path)
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{file_field}\"; "
                 f"filename=\"{p.name}\"\r\nContent-Type: application/octet-stream\r\n\r\n"
                 .encode() + p.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def transcript_text(result):
    words = result.get("words") or []
    if not any(w.get("speaker_id") for w in words):
        return result.get("text", "")
    lines, speaker, buf = [], None, []
    for w in words:
        if w.get("type") == "spacing":
            buf.append(w.get("text", " "))
            continue
        sp = w.get("speaker_id")
        if sp != speaker and buf:
            lines.append(f"{speaker}: {''.join(buf).strip()}")
            buf = []
        speaker = sp
        buf.append(w.get("text", ""))
    if buf:
        lines.append(f"{speaker}: {''.join(buf).strip()}")
    return "\n".join(lines)


def cmd_stt(a):
    if not Path(a.audio).exists():
        die(f"file not found: {a.audio}")
    fields = {"model_id": a.model}
    if a.language:
        fields["language_code"] = a.language
    if a.diarize:
        fields["diarize"] = "true"
    if a.speakers:
        fields["num_speakers"] = str(a.speakers)
    out = Path(a.out or Path(a.audio).with_suffix(".transcript.json"))
    if a.dry_run:
        print(json.dumps({"endpoint": f"POST {base_url()}/v1/speech-to-text",
                          "fields": fields, "file": a.audio, "out": str(out)}, indent=2))
        return
    key = api_key(False)
    body, ctype = multipart(fields, "file", a.audio)
    data, _ = request("POST", "/v1/speech-to-text", key, body=body,
                      headers={"Content-Type": ctype}, timeout=900)
    result = json.loads(data)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    txt = out.with_suffix(".txt")
    txt.write_text(transcript_text(result) + "\n")
    log_activity(f"stt {a.audio} -> {txt}")
    print(f"saved {out} and {txt}")


# ------------------------------------------------------------------ listings
def cmd_voices(a):
    data, _ = request("GET", "/v1/voices", api_key(False))
    for v in json.loads(data).get("voices", []):
        labels = ", ".join(f"{k}:{x}" for k, x in (v.get("labels") or {}).items())
        print(f"{v.get('name', ''):<28} {v['voice_id']}  {v.get('category', ''):<12} {labels}")


def cmd_models(a):
    data, _ = request("GET", "/v1/models", api_key(False))
    for m in json.loads(data):
        langs = len(m.get("languages") or [])
        print(f"{m['model_id']:<32} {m.get('name', '')}  ({langs} languages)")


def main(argv=None):
    p = argparse.ArgumentParser(prog="voice.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("tts", help="text to speech")
    s.add_argument("text", nargs="?", help="text to speak, or - for stdin")
    s.add_argument("--file", help="read text from a file (markdown is cleaned up)")
    s.add_argument("--out", required=True, help="output audio file, e.g. voiceover.mp3")
    s.add_argument("--voice", default=os.environ.get("ELEVENLABS_VOICE", DEFAULT_VOICE),
                   help="voice name or id (default: $ELEVENLABS_VOICE or a stock voice)")
    s.add_argument("--model", default=os.environ.get("ELEVENLABS_MODEL", DEFAULT_TTS_MODEL),
                   help="eleven_multilingual_v2 (default), eleven_v3 (most expressive), ...")
    s.add_argument("--format", default=DEFAULT_FORMAT, help="e.g. mp3_44100_128, wav_44100")
    s.add_argument("--language", help="ISO language code, e.g. hi, en, es")
    s.add_argument("--stability", type=float)
    s.add_argument("--similarity-boost", dest="similarity_boost", type=float)
    s.add_argument("--style", type=float)
    s.add_argument("--speed", type=float)
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_tts)

    s = sub.add_parser("stt", help="speech to text (transcribe audio or video)")
    s.add_argument("audio")
    s.add_argument("--out", help="output .json (a .txt is written next to it)")
    s.add_argument("--model", default=DEFAULT_STT_MODEL)
    s.add_argument("--language", help="ISO language code; auto-detected if omitted")
    s.add_argument("--diarize", action="store_true", help="label who is speaking")
    s.add_argument("--speakers", type=int, help="expected number of speakers")
    s.add_argument("--dry-run", action="store_true")
    s.set_defaults(fn=cmd_stt)

    sub.add_parser("voices", help="list voices").set_defaults(fn=cmd_voices)
    sub.add_parser("models", help="list models").set_defaults(fn=cmd_models)

    a = p.parse_args(argv)
    if a.cmd == "tts" and not (a.text or a.file):
        p.error("tts needs text or --file")
    a.fn(a)


if __name__ == "__main__":
    main()
