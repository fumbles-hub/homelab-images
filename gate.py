#!/usr/bin/env python3
"""Decide whether a freshly built image may be published.

usage: gate.py NEW.json BASE.json     (Trivy JSON reports, CRITICAL+HIGH only)

Exit codes:
  0  publish   (no more Criticals or Highs than the upstream base, and strictly fewer of one)
  3  hold      (nothing improved; keep what is already published)
  4  refuse    (the patched image is WORSE than upstream; fail the run loudly)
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

def main(argv):
    if len(argv) != 3:
        print("usage: gate.py NEW.json BASE.json"); return 4
    try:
        nc, nh = count(argv[1]); bc, bh = count(argv[2])
    except Exception as e:
        print("gate: cannot read reports: %s" % e); return 4
    print("upstream base : %d critical, %d high" % (bc, bh))
    print("patched image : %d critical, %d high" % (nc, nh))
    if nc > bc or nh > bh:
        print("RESULT: REFUSE - patched image is worse than upstream"); return 4
    if (nc, nh) == (bc, bh):
        print("RESULT: HOLD - no improvement over upstream, nothing published"); return 3
    print("RESULT: PUBLISH - fewer findings than upstream"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
