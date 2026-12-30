#!/usr/bin/env python3
"""Decide whether a freshly built image may be published.

usage: gate.py NEW.json BASE.json [PUBLISHED.json]     (Trivy JSON reports, CRITICAL+HIGH only)

NEW is the candidate, BASE the upstream image it is built on, PUBLISHED the image
already on ghcr.io (leave it out when nothing has been published yet).

Exit codes:
  0  publish   (the candidate is better than what is already published, or, when nothing
                is published yet, better than upstream)
  3  hold      (no improvement: keep what is already published)
  4  refuse    (the candidate is WORSE than upstream: fail the run loudly)

"Better" means fewer Criticals, or the same Criticals and fewer Highs.
"""
import json, sys

def count(path):
    d = json.load(open(path))
    seen = set()
    for res in d.get("Results") or []:
        for v in res.get("Vulnerabilities") or []:
            sev = v.get("Severity")
            if sev in ("CRITICAL", "HIGH"):
                seen.add((v.get("VulnerabilityID"), v.get("PkgName"), v.get("InstalledVersion"), sev))
    return (sum(1 for s in seen if s[3] == "CRITICAL"), sum(1 for s in seen if s[3] == "HIGH"))

def better(a, b):
    """True when a is strictly better than b (Criticals first, then Highs)."""
    return a[0] < b[0] or (a[0] == b[0] and a[1] < b[1])

def main(argv):
    if len(argv) not in (3, 4):
        print("usage: gate.py NEW.json BASE.json [PUBLISHED.json]"); return 4
    try:
        new = count(argv[1]); base = count(argv[2])
        pub = count(argv[3]) if len(argv) == 4 else None
    except Exception as e:
        print("gate: cannot read reports: %s" % e); return 4
    print("upstream base   : %d critical, %d high" % base)
    if pub is not None:
        print("published image : %d critical, %d high" % pub)
    print("new candidate   : %d critical, %d high" % new)
    if new[0] > base[0] or new[1] > base[1]:
        print("RESULT: REFUSE - the candidate is worse than upstream"); return 4
    ref, label = (pub, "the published image") if pub is not None else (base, "upstream")
    if better(new, ref):
        print("RESULT: PUBLISH - fewer findings than %s" % label); return 0
    print("RESULT: HOLD - no improvement over %s, nothing published" % label); return 3

if __name__ == "__main__":
    sys.exit(main(sys.argv))
