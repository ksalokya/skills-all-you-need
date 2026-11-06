#!/usr/bin/env python3
"""check_domains.py - check whether domain names are registered, using RDAP.

  check_domains.py billbird                         billbird.com, .net, .in, .io, .ai, .app, .co
  check_domains.py billbird lumio --tlds com,in     several names, chosen TLDs
  check_domains.py billbird --variants              also try getbillbird, billbirdapp, billbirdhq...
  check_domains.py billbird.com --json              machine-readable output

How it works: .com and .net are asked directly at Verisign's RDAP server
(rdap.verisign.com), the registry for those TLDs. Other TLDs are routed through IANA's
RDAP bootstrap list to their own registry. A registry answer of:
  200  -> TAKEN (shows registrar, created and expiry dates)
  404  -> NOT REGISTERED (likely available; confirm at a registrar before relying on it)
Some registries return 404 for premium or reserved names, and some country TLDs have no
RDAP at all; those are reported as needing a registrar check. Results are a point-in-time
lookup, not a reservation. Standard library only.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

VERISIGN = os.environ.get("RDAP_VERISIGN_BASE", "https://rdap.verisign.com")
BOOTSTRAP_URL = os.environ.get("RDAP_BOOTSTRAP_URL", "https://data.iana.org/rdap/dns.json")
DEFAULT_TLDS = ["com", "net", "in", "io", "ai", "app", "co"]
UNRELIABLE_404 = {"ai", "io"}            # premium/reserved names can show as 404
PREFIXES = ["get", "try", "use", "join"]
SUFFIXES = ["app", "hq", "labs", "now"]
UA = "skills-all-you-need-domains/1.0"


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def fetch(url, accept="application/rdap+json", timeout=20):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except (urllib.error.URLError, TimeoutError) as e:
        return None, str(getattr(e, "reason", e)).encode()


_bootstrap = None


def rdap_base(tld):
    """Return the RDAP base URL for a TLD, Verisign first for .com and .net."""
    if tld in ("com", "net"):
        return f"{VERISIGN}/{tld}/v1/"
    global _bootstrap
    if _bootstrap is None:
        code, body = fetch(BOOTSTRAP_URL, accept="application/json")
        _bootstrap = {}
        if code == 200:
            for tlds, urls in json.loads(body).get("services", []):
                https = [u for u in urls if u.startswith("https")] or urls
                for t in tlds:
                    _bootstrap[t.lower()] = https[0]
    return _bootstrap.get(tld)


def event_date(data, action):
    for e in data.get("events", []):
        if e.get("eventAction") == action:
            return e.get("eventDate", "")[:10]
    return ""


def registrar(data):
    for ent in data.get("entities", []):
        if "registrar" in (ent.get("roles") or []):
            for item in (ent.get("vcardArray") or [None, []])[1]:
                if item and item[0] == "fn":
                    return item[3]
            return ent.get("handle", "")
    return ""


def check(domain, retries=2):
    domain = domain.lower().strip().rstrip(".")
    tld = domain.rsplit(".", 1)[-1]
    base = rdap_base(tld)
    row = {"domain": domain, "checked": now().isoformat().replace("+00:00", "Z")}
    if not base:
        row.update(status="unknown", note=f".{tld} has no public RDAP server; check at a registrar or the registry's WHOIS")
        return row
    url = base.rstrip("/") + "/domain/" + domain
    row["source"] = url
    for attempt in range(retries + 1):
        code, body = fetch(url)
        if code != 429:
            break
        time.sleep(2 * (attempt + 1))
    if code == 200:
        try:
            data = json.loads(body)
        except ValueError:
            data = {}
        row.update(status="taken", registrar=registrar(data),
                   created=event_date(data, "registration"),
                   expires=event_date(data, "expiration"),
                   flags=", ".join(data.get("status", [])))
    elif code == 404:
        row["status"] = "not registered"
        row["note"] = ("registry can hide premium or reserved names; confirm at a registrar"
                       if tld in UNRELIABLE_404 else "likely available; confirm at a registrar")
    elif code == 429:
        row.update(status="unknown", note="rate limited by the registry; try again in a minute")
    else:
        row.update(status="unknown", note=f"registry answered {code}: {body[:120].decode(errors='ignore')}")
    return row


def candidates(names, tlds, variants):
    out = []
    for n in names:
        n = n.lower().strip()
        if "." in n:
            out.append(n)
            continue
        if not re.fullmatch(r"[a-z0-9-]{1,63}", n) or n.startswith("-") or n.endswith("-"):
            print(f"domains: skipping invalid name '{n}'", file=sys.stderr)
            continue
        labels = [n]
        if variants:
            labels += [p + n for p in PREFIXES] + [n + s for s in SUFFIXES]
        for label in labels:
            out += [f"{label}.{t}" for t in tlds] if label == n else [f"{label}.com"]
    return list(dict.fromkeys(out))


def log_activity(line):
    root = Path(os.environ.get("AOS_ROOT") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    ws = root / "workspace"
    if ws.exists():
        with open(ws / "activity.log", "a") as f:
            f.write(f"{now().isoformat().replace('+00:00', 'Z')}  domains: {line}\n")


def main(argv=None):
    p = argparse.ArgumentParser(prog="check_domains.py", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("names", nargs="+", help="names (billbird) or full domains (billbird.in)")
    p.add_argument("--tlds", default=",".join(DEFAULT_TLDS),
                   help=f"comma-separated TLDs for bare names (default: {','.join(DEFAULT_TLDS)})")
    p.add_argument("--variants", action="store_true",
                   help="also check get/try/use/join<name>.com and <name>app/hq/labs/now.com")
    p.add_argument("--delay", type=float, default=0.3, help="seconds between lookups (be polite)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    tlds = [t.strip(". ").lower() for t in a.tlds.split(",") if t.strip()]
    rows = []
    for i, d in enumerate(candidates(a.names, tlds, a.variants)):
        if i:
            time.sleep(a.delay)
        rows.append(check(d))
    if a.json:
        print(json.dumps(rows, indent=2))
    else:
        w = max(len(r["domain"]) for r in rows) + 2
        for r in rows:
            if r["status"] == "taken":
                info = ", ".join(x for x in [r.get("registrar"), r.get("created") and "since " + r["created"],
                                             r.get("expires") and "expires " + r["expires"]] if x)
            else:
                info = r.get("note", "")
            print(f"{r['domain']:<{w}} {r['status'].upper():<16} {info}")
        print(f"\nChecked {rows[0]['checked']} via RDAP (.com/.net at Verisign). "
              "A lookup is not a reservation.")
    free = sum(r["status"] == "not registered" for r in rows)
    log_activity(f"checked {len(rows)} domains, {free} not registered")


if __name__ == "__main__":
    main()
