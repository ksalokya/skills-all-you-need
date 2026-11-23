#!/usr/bin/env python3
"""check_email_dns - is a domain set up to send email that lands in the inbox?

  check_email_dns.py check example.com [--dkim-selector s1]

Looks up MX, SPF, DMARC and (with a selector) DKIM through Google Public DNS.
Results are timestamped. Unreachable DNS is reported as UNKNOWN, never a guess.
Standard library only.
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

DOH = os.environ.get("VERIFY_DOH_URL", "https://dns.google/resolve")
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
            f.write(f"{now()}  check_email_dns: {line}\n")


def dns(name, rtype):
    code, _, body, _, _ = http(f"{DOH}?name={urllib.parse.quote(name)}&type={rtype}",
                               headers={"Accept": "application/dns-json"})
    if code != 200:
        return None
    data = json.loads(body)
    return [x["data"].replace('" "', "").strip('"') for x in data.get("Answer", [])
            if x.get("type") in (15, 16)]


def cmd_email_dns(a):
    d = a.domain.lower().strip()
    r = Report(f"Email sending setup for {d}", DOH)
    mx = dns(d, "MX")
    if mx is None:
        r.add(UNKNOWN, "DNS lookup", "could not reach the DNS service")
        return r
    r.add(PASS if mx else FAIL, "MX (receives mail)", ", ".join(mx) if mx else "no MX record: replies will bounce")
    spf = [t for t in (dns(d, "TXT") or []) if t.lower().startswith("v=spf1")]
    if not spf:
        r.add(FAIL, "SPF", "missing: add a TXT record starting v=spf1 listing your senders")
    elif len(spf) > 1:
        r.add(FAIL, "SPF", "more than one SPF record: merge them into one")
    else:
        s = spf[0]
        st = WARN if "+all" in s or "?all" in s else PASS
        r.add(st, "SPF", s + ("  (+all/?all lets anyone send as you)" if st == WARN else ""))
        if len(re.findall(r"\b(include:|a\b|mx\b|ptr|exists:|redirect=)", s)) > 10:
            r.add(WARN, "SPF lookups", "more than 10 DNS lookups: receivers may reject it")
    dm = [t for t in (dns(f"_dmarc.{d}", "TXT") or []) if t.lower().startswith("v=dmarc1")]
    if not dm:
        r.add(FAIL, "DMARC", f"missing: add TXT at _dmarc.{d}, e.g. v=DMARC1; p=none; rua=mailto:dmarc@{d}")
    else:
        pol = (re.search(r"\bp=(\w+)", dm[0]) or [None, "?"])[1].lower()
        r.add(WARN if pol == "none" else PASS, "DMARC", dm[0] +
              ("  (p=none only monitors; move to quarantine once reports look clean)" if pol == "none" else ""))
    if a.dkim_selector:
        dk = [t for t in (dns(f"{a.dkim_selector}._domainkey.{d}", "TXT") or []) if "p=" in t]
        r.add(PASS if dk else FAIL, f"DKIM ({a.dkim_selector})", "key published" if dk else
              f"no key at {a.dkim_selector}._domainkey.{d}: get the record from your email provider")
    else:
        r.add(INFO, "DKIM", "pass --dkim-selector <name> from your email provider to check it")
    return r

def main(argv=None):
    p = argparse.ArgumentParser(prog="check_email_dns", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="machine-readable output")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("check", help="MX, SPF, DMARC, DKIM")
    s.add_argument("domain")
    s.add_argument("--dkim-selector")
    s.set_defaults(fn=cmd_email_dns)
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
