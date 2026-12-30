#!/usr/bin/env python3
"""Derive dated counts from the site's data files and report verification status.

Usage:  python3 scripts/data_summary.py
Counts are computed from _data/*.yml, never typed by hand. "verified" counts
show how much of each data set the owner has confirmed.
"""
from collections import Counter
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "_data"


def load(name):
    return yaml.safe_load((DATA / f"{name}.yml").read_text(encoding="utf-8"))


def verified(items):
    return sum(1 for i in items if i.get("verified"))


def main():
    profile = load("profile")
    print(f"Profile data as of {profile['as_of']}")

    s = load("students")
    studs = s["students"]
    print(f"\nStudents (as of {s['as_of']}): {len(studs)} total, {verified(studs)} verified")
    for status in ("current", "completed"):
        group = [x for x in studs if x["status"] == status]
        by_level = Counter(x["level"] for x in group)
        print(f"  {status:9} {len(group):2}  " + ", ".join(f"{k}={v}" for k, v in sorted(by_level.items())))

    pubs = load("publications")
    print(f"\nPublications: {len(pubs)} total, {verified(pubs)} verified")
    for (t, st), n in sorted(Counter((p["type"], p.get("status", "?")) for p in pubs).items()):
        print(f"  {t:10} {st:10} {n:2}")

    grants = [g for a in load("funding") for p in a["programs"] for g in p["grants"]]
    print(f"\nFunding: {len(grants)} entries, {verified(grants)} verified")
    for role in sorted({g["role"] for g in grants}):
        rg = [g for g in grants if g["role"] == role]
        ok = [g for g in rg if g.get("status") == "awarded" and g.get("verified")]
        print(f"  {role:24} entries={len(rg)}  listed=CAD {sum(g['amount'] for g in rg):>9,}"
              f"  publishable (awarded+verified)=CAD {sum(g['amount'] for g in ok):>9,}")

    links = profile["profiles"]
    print("\nExternal profiles:")
    for k, v in links.items():
        state = "verified" if v.get("verified") else ("MISSING" if not v.get("url") else "unverified")
        print(f"  {k:15} {state:10} {v.get('url') or '-'}")


if __name__ == "__main__":
    main()
