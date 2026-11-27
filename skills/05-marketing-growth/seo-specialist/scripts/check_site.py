#!/usr/bin/env python3
"""check_site - check a live website: SEO basics, security headers and broken links.

  check_site.py page https://example.com
  check_site.py links README.md https://example.com/blog

Results are timestamped with their source. Pages that cannot be reached are UNKNOWN or
FAIL, never guessed. Exits 1 when a check fails. Standard library only.
"""
import argparse
import datetime as dt
import html.parser
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (compatible; skills-all-you-need-check/1.0)"
PASS, WARN, FAIL, INFO, UNKNOWN = "PASS", "WARN", "FAIL", "INFO", "UNKNOWN"


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def http(url, data=None, method=None, headers=None, timeout=20):
    """Return (status, headers, body, final_url, seconds). status None = unreachable."""
    h = {"User-Agent": UA, **(headers or {})}
    if data is not None and not isinstance(data, bytes):
        data = json.dumps(data).encode()
        h.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, dict(r.headers), r.read(), r.geturl(), time.time() - t
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers or {}), e.read(), url, time.time() - t
    except Exception as e:  # noqa: BLE001 - report any network failure as unreachable
        return None, {}, str(getattr(e, "reason", e)).encode(), url, time.time() - t


def unreachable(body):
    return f"could not reach the source: {body.decode(errors='ignore')[:140]}"


class Report:
    def __init__(self, title, source):
        self.title, self.source, self.checked, self.items = title, source, now(), []

    def add(self, status, check, detail=""):
        self.items.append({"status": status, "check": check, "detail": detail})

    def as_dict(self):
        return {"title": self.title, "source": self.source, "checked": self.checked, "results": self.items}

    def print(self):
        print(f"\n{self.title}")
        for i in self.items:
            print(f"  {i['status']:<8} {i['check']:<28} {i['detail']}")
        print(f"  checked {self.checked} via {self.source}")


def log_activity(line):
    root = Path(os.environ.get("AOS_ROOT") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    if (root / "workspace").exists():
        with open(root / "workspace" / "activity.log", "a") as f:
            f.write(f"{now()}  check_site: {line}\n")


class PageParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.in_title, self.meta, self.links, self.h1 = "", False, {}, [], 0
        self.lang, self.imgs, self.imgs_no_alt, self.canonical, self.hrefs = "", 0, 0, "", []

    def handle_starttag(self, tag, attrs):
        at = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = at.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (at.get("name") or at.get("property") or "").lower()
            if key:
                self.meta[key] = at.get("content", "")
        elif tag == "link" and "canonical" in at.get("rel", "").lower():
            self.canonical = at.get("href", "")
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.imgs += 1
            if "alt" not in at:
                self.imgs_no_alt += 1
        if tag == "a" and at.get("href"):
            self.hrefs.append(at["href"])

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def cmd_page(a):
    url = a.url if re.match(r"https?://", a.url) else "https://" + a.url
    r = Report(f"Page check for {url}", url)
    code, hdr, body, final, secs = http(url)
    if code is None:
        r.add(UNKNOWN, "reachable", unreachable(body))
        return r
    hdr = {k.lower(): v for k, v in hdr.items()}
    r.add(PASS if code == 200 else FAIL, "status", f"{code}{'  (redirected to ' + final + ')' if final != url else ''}")
    r.add(PASS if final.startswith("https://") else FAIL, "HTTPS", final)
    r.add(PASS if secs < 1.5 else WARN, "response time", f"{secs:.2f}s for the HTML")
    p = PageParser()
    p.feed(body.decode(errors="ignore"))
    t = p.title.strip()
    r.add(PASS if 30 <= len(t) <= 60 else WARN, "title (30-60 chars)", f"{len(t)} chars: {t[:70]}" if t else "missing")
    md = p.meta.get("description", "").strip()
    r.add(PASS if 70 <= len(md) <= 160 else WARN, "meta description (70-160)", f"{len(md)} chars" if md else "missing")
    r.add(PASS if p.h1 == 1 else WARN, "one H1", f"{p.h1} found")
    r.add(PASS if p.canonical else WARN, "canonical link", p.canonical or "missing")
    robots = (p.meta.get("robots", "") + " " + hdr.get("x-robots-tag", "")).lower()
    r.add(FAIL if "noindex" in robots else PASS, "indexable", "noindex set: search engines will skip it" if "noindex" in robots else "no noindex")
    r.add(PASS if p.meta.get("viewport") else WARN, "mobile viewport", "set" if p.meta.get("viewport") else "missing")
    r.add(PASS if p.lang else WARN, "html lang", p.lang or "missing")
    og = [k for k in ("og:title", "og:description", "og:image") if p.meta.get(k)]
    r.add(PASS if len(og) == 3 else WARN, "social preview (Open Graph)", ", ".join(og) or "missing")
    r.add(PASS if p.imgs_no_alt == 0 else WARN, "image alt text", f"{p.imgs_no_alt} of {p.imgs} images without alt")
    sec = {"strict-transport-security": "HSTS", "content-security-policy": "Content-Security-Policy",
           "x-content-type-options": "X-Content-Type-Options", "referrer-policy": "Referrer-Policy"}
    for k, label in sec.items():
        r.add(PASS if k in hdr else WARN, label, hdr.get(k, "missing")[:80])
    framing = "x-frame-options" in hdr or "frame-ancestors" in hdr.get("content-security-policy", "")
    r.add(PASS if framing else WARN, "clickjacking protection", "set" if framing else "missing X-Frame-Options or frame-ancestors")
    if "server" in hdr and re.search(r"\d", hdr["server"]):
        r.add(WARN, "server version exposed", hdr["server"])
    return r

def cmd_links(a):
    reports = []
    for src in a.sources:
        if re.match(r"https?://", src):
            code, _, body, final, _ = http(src)
            if code is None:
                rep = Report(f"Links in {src}", src)
                rep.add(UNKNOWN, "reachable", unreachable(body))
                reports.append(rep)
                continue
            p = PageParser()
            p.feed(body.decode(errors="ignore"))
            urls = [urllib.parse.urljoin(final, h) for h in p.hrefs]
        else:
            text = Path(src).read_text(errors="ignore")
            urls = re.findall(r"https?://[^\s)\]\"'<>`]+", text)
        urls = [u.rstrip(".,;:") for u in urls if u.startswith("http")]
        urls = list(dict.fromkeys(u.split("#")[0] for u in urls))[: a.max]
        rep = Report(f"Links in {src} ({len(urls)} checked)", "each link, HEAD then GET")
        for u in urls:
            code, _, body, final, _ = http(u, method="HEAD", timeout=12)
            if code in (None, 403, 405, 501):
                code, _, body, final, _ = http(u, timeout=12)
            if code is None:
                rep.add(FAIL, "unreachable", u)
            elif code >= 400:
                rep.add(FAIL, f"HTTP {code}", u)
            elif final.rstrip("/") != u.rstrip("/"):
                rep.add(INFO, "redirects", f"{u} -> {final}")
        if not any(i["status"] == FAIL for i in rep.items):
            rep.add(PASS, "all links", f"{len(urls)} links answer")
        reports.append(rep)
    return reports

def main(argv=None):
    p = argparse.ArgumentParser(prog="check_site", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="machine-readable output")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("page", help="SEO basics and security headers of a live page")
    s.add_argument("url")
    s.set_defaults(fn=cmd_page)
    s = sub.add_parser("links", help="broken links in files or pages")
    s.add_argument("sources", nargs="+")
    s.add_argument("--max", type=int, default=200, help="most links to check per source")
    s.set_defaults(fn=cmd_links)
    a = p.parse_args(argv)
    out = a.fn(a)
    reports = out if isinstance(out, list) else [out]
    if a.json:
        print(json.dumps([x.as_dict() for x in reports], indent=2))
    else:
        for x in reports:
            x.print()
    fails = sum(i["status"] == FAIL for x in reports for i in x.items)
    log_activity(f"{a.cmd}: {fails} failed check(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
