#!/usr/bin/env python3
"""Bring this catalogue up to date with the one that stardiscovery.ai publishes.

The workflow .github/workflows/publish.yml runs this once a day. It reads the manifest at
https://stardiscovery.ai/catalogue/manifest.json, which points to two tables and to each star's phase plot
with its checksum:

  stars.csv                     the eclipsing binaries for which we found no earlier report;
  found_earlier_by_others.csv   stars our search found on its own, but that others recorded first:
                                who was first, when, and how much earlier than us (since version 8).

Rows of stars.csv are never changed by this job. A new star is added at the end, with its phase plot.
A star leaves stars.csv only when the site lists it in the manifest's "moved_to_earlier" and in
found_earlier_by_others.csv: an earlier record of its signal turned up after we published it.
found_earlier_by_others.csv is replaced by the site's copy whenever it changes, checked against its SHA-256.
When anything changed, the version in .zenodo.json goes up by one, the README's list of versions gets a line,
and it prints "version=<n>" for the workflow and writes the release notes; otherwise it prints nothing.

It stops with an error, and so publishes nothing, when a star already published is missing from the site's
catalogue without being moved, when the columns change, when a file does not match its checksum, when a star
would be in both tables, or when more than MAX_NEW stars arrive or more than MAX_MOVED leave at once. GitHub
then emails the repository owner that the job failed. The manifest's "publish": false pauses it.

Test: CATALOGUE_MANIFEST=file:///path/to/manifest.json python3 tools/update_catalogue.py --notes /tmp/notes.md
"""
import argparse
import csv
import datetime
import hashlib
import io
import json
import os
import sys
import urllib.request

MANIFEST = os.environ.get("CATALOGUE_MANIFEST", "https://stardiscovery.ai/catalogue/manifest.json")
SITE = "https://stardiscovery.ai/"
MAX_NEW = 50
MAX_MOVED = 20
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!-- The daily job adds each new version above this line. -->"
EARLIER = "found_earlier_by_others.csv"
DESCRIPTION = (
    "<p>Version {version}, {date}: {total} stars for which we found no earlier report, {new} of them added in this version; "
    "{earlier} stars that our search found on its own but that others recorded first.</p>"
    "<p>The catalogue of eclipsing binary stars found in NASA TESS full-frame images by Star Discovery AI, "
    "an automated search of TESS light curves. stars.csv lists the stars for which we found no earlier report, with their Gaia DR3 and TIC "
    "names, position, type, period, epoch of primary minimum, eclipse depths and TESS magnitudes; phase_plots/ holds "
    "their folded TESS light curves. found_earlier_by_others.csv lists the stars our search found on its own but that "
    "others recorded first: who was first, when, what they recorded, and how much earlier than us. README.md describes "
    "the search, the checks and the columns.</p>"
    "<p>Version 1 (12 stars) was archived separately: 10.5281/zenodo.25124032.</p>"
    "<p>Project page: https://stardiscovery.ai/</p>"
)


def fetch(url):
    # Only the site is read; local files only in a test, when the manifest itself is a local file.
    allowed = (SITE, "file://") if MANIFEST.startswith("file://") else (SITE,)
    if not url.startswith(allowed):
        sys.exit(f"refusing to read {url}: only {SITE} is read")
    req = urllib.request.Request(url, headers={"User-Agent": "star-discovery-catalogue (GitHub Actions)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def table(text):
    reader = csv.DictReader(io.StringIO(text, newline=""))
    rows = list(reader)
    return list(reader.fieldnames or []), rows


def long_date(d):
    return f"{d.day} {d.strftime('%B')} {d.year}"


def main():
    ap = argparse.ArgumentParser(description="Bring this catalogue up to date with stardiscovery.ai.")
    ap.add_argument("--notes", required=True, help="where to write the release notes")
    a = ap.parse_args()

    man = json.loads(fetch(MANIFEST))
    if man.get("publish") is not True:
        print("publishing is paused on stardiscovery.ai", file=sys.stderr)
        return
    site_cols, site_rows = table(fetch(man["stars_csv"]).decode("utf-8"))

    path = os.path.join(HERE, "stars.csv")
    with open(path, encoding="utf-8", newline="") as fh:
        text = fh.read()
    cols, rows = table(text)
    if site_cols != cols:
        sys.exit("the columns of stars.csv differ on stardiscovery.ai; a person should look first")

    # The second table: stars that others recorded first.
    earlier_text, earlier_rows = None, []
    if man.get("earlier_csv"):
        data = fetch(man["earlier_csv"])
        if hashlib.sha256(data).hexdigest() != man.get("earlier_sha256"):
            sys.exit(f"{EARLIER} does not match its checksum")
        earlier_text = data.decode("utf-8")
        ecols, earlier_rows = table(earlier_text)
        for c in ("gaia_dr3", "first_record_by", "first_record_date", "they_were_first_by"):
            if c not in ecols:
                sys.exit(f"{EARLIER} on stardiscovery.ai has no column {c}; a person should look first")
    earlier_ids = {r["gaia_dr3"] for r in earlier_rows}
    may_move = set(man.get("moved_to_earlier") or []) & earlier_ids

    site_ids = {r["gaia_dr3"] for r in site_rows}
    known = {r["gaia_dr3"] for r in rows}
    lost = sorted(g for g in known - site_ids if g not in may_move)
    if lost:
        sys.exit("stars already published are missing on stardiscovery.ai: " + ", ".join(lost))
    moved = [r for r in rows if r["gaia_dr3"] not in site_ids]
    if len(moved) > MAX_MOVED:
        sys.exit(f"{len(moved)} stars would leave stars.csv at once, more than {MAX_MOVED}; a person should look first")
    new = [r for r in site_rows if r["gaia_dr3"] not in known]
    ids = [r["gaia_dr3"] for r in new]
    if len(set(ids)) != len(ids):
        sys.exit("a new star appears twice in stars.csv on stardiscovery.ai")
    both = sorted(set(ids) & earlier_ids)
    if both:
        sys.exit("stars in both stars.csv and " + EARLIER + " on stardiscovery.ai: " + ", ".join(both))
    if len(new) > MAX_NEW:
        sys.exit(f"{len(new)} new stars at once, more than {MAX_NEW}; a person should look first")

    epath = os.path.join(HERE, EARLIER)
    old_earlier = open(epath, encoding="utf-8", newline="").read() if os.path.exists(epath) else None
    earlier_changed = earlier_text is not None and earlier_text != old_earlier
    if not new and not moved and not earlier_changed:
        print("nothing new", file=sys.stderr)
        return

    # Every check first, then the writes: a failure leaves the repository as it was.
    plots = {p["file"]: p for p in man.get("plots", [])}
    got = {}
    for r in new:
        name = f"phase_{r['registry_no'] or r['gaia_dr3']}.png"
        p = plots.get(name)
        if not p:
            sys.exit(f"the manifest lists no phase plot {name}")
        if os.path.exists(os.path.join(HERE, "phase_plots", name)):
            sys.exit(f"phase_plots/{name} already exists")
        data = fetch(p["url"])
        if hashlib.sha256(data).hexdigest() != p.get("sha256"):
            sys.exit(f"{name} does not match its checksum")
        got[name] = data

    readme_path = os.path.join(HERE, "README.md")
    with open(readme_path, encoding="utf-8") as fh:
        readme = fh.read()
    if MARK not in readme:
        sys.exit("README.md has lost the line that marks where new versions go")
    zpath = os.path.join(HERE, ".zenodo.json")
    with open(zpath, encoding="utf-8") as fh:
        z = json.load(fh)

    version = int(z.get("version") or 1) + 1
    kept = [r for r in rows if r["gaia_dr3"] in site_ids]
    total = len(kept) + len(new)
    n_earlier = len(earlier_rows) if earlier_text is not None else 0
    today = long_date(datetime.datetime.now(datetime.timezone.utc).date())

    os.makedirs(os.path.join(HERE, "phase_plots"), exist_ok=True)
    for name, data in got.items():
        with open(os.path.join(HERE, "phase_plots", name), "wb") as fh:
            fh.write(data)
    eol = "\r\n" if "\r\n" in text else "\n"
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator=eol)
        w.writeheader()
        w.writerows(kept + new)
    if earlier_changed:
        with open(epath, "w", encoding="utf-8", newline="") as fh:
            fh.write(earlier_text)

    z["version"] = str(version)
    z["description"] = DESCRIPTION.format(version=version, date=today, total=total, new=len(new), earlier=n_earlier)
    with open(zpath, "w", encoding="utf-8") as fh:
        json.dump(z, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    line = f"- Version {version}, {today}: {total} stars, {len(new)} new"
    if moved:
        line += f", {len(moved)} moved to {EARLIER}"
    if earlier_changed:
        line += f"; {EARLIER}: {n_earlier} stars"
    with open(readme_path, "w", encoding="utf-8") as fh:
        fh.write(readme.replace(MARK, f"{line}.\n{MARK}", 1))

    notes = []
    if new:
        word = "star" if len(new) == 1 else "stars"
        notes += [f"{len(new)} new eclipsing binary {word}, {total} in stars.csv.", "",
                  "| No. | Gaia DR3 | TIC | Type | Period (days) | Found |", "|---|---|---|---|---|---|"]
        notes += [f"| {r['registry_no'] or '-'} | {r['gaia_dr3']} | {r['tic']} | {r['type']} | {r['period_d']} | {r['found']} |"
                  for r in new]
        notes += [""]
    if moved:
        why = {r["gaia_dr3"]: r for r in earlier_rows}
        notes += [f"{len(moved)} stars moved from stars.csv to {EARLIER}: an earlier record of their signal turned up after we published them.", "",
                  "| No. | Gaia DR3 | First recorded by | Date | How much earlier |", "|---|---|---|---|---|"]
        notes += [f"| {r['registry_no'] or '-'} | {r['gaia_dr3']} | {why[r['gaia_dr3']]['first_record_by']} | "
                  f"{why[r['gaia_dr3']].get('first_record_date_text') or why[r['gaia_dr3']]['first_record_date']} | "
                  f"{why[r['gaia_dr3']]['they_were_first_by']} |" for r in moved]
        notes += [""]
    if earlier_changed:
        notes += [f"{EARLIER}: {n_earlier} stars that our search found on its own but that others recorded first, "
                  "with who was first, when, and how much earlier than us.", ""]
    notes += ["Zenodo archives this release with its own DOI."]
    with open(a.notes, "w", encoding="utf-8") as fh:
        fh.write("\n".join(notes) + "\n")
    print(f"version={version}")


if __name__ == "__main__":
    main()
