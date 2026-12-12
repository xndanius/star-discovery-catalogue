#!/usr/bin/env python3
"""Bring this catalogue up to date with the one that stardiscovery.ai publishes.

The workflow .github/workflows/publish.yml runs this once a day. It reads the manifest at
https://stardiscovery.ai/catalogue/manifest.json, which points to the full stars.csv and to each
star's phase plot with its checksum. Stars already in this repository are never changed or removed:
new stars are added at the end of stars.csv with their phase plots, the version in .zenodo.json goes
up by one and the README's list of versions gets a line. When there is something new, it prints
"version=<n>" for the workflow and writes the release notes; otherwise it prints nothing.

It stops with an error, and so publishes nothing, when a star already published is missing from the
site's catalogue, when the columns change, when a phase plot does not match its checksum, or when more
than MAX_NEW stars arrive at once. GitHub then emails the repository owner that the job failed.
The manifest's "publish": false pauses it.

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
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!-- The daily job adds each new version above this line. -->"
DESCRIPTION = (
    "<p>Version {version}, {date}: {total} stars, {new} of them new in this version.</p>"
    "<p>The catalogue of new eclipsing binary stars found in NASA TESS full-frame images by Star Discovery AI, "
    "an automated search of TESS light curves. Each star is listed in stars.csv with its Gaia DR3 and TIC names, "
    "position, type, period, epoch of primary minimum, eclipse depths and TESS magnitudes; phase_plots/ holds its "
    "folded TESS light curve. README.md describes the search, the checks and the columns.</p>"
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
    ap = argparse.ArgumentParser(description="Add the new stars from stardiscovery.ai to this catalogue.")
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

    known = {r["gaia_dr3"] for r in rows}
    lost = sorted(known - {r["gaia_dr3"] for r in site_rows})
    if lost:
        sys.exit("stars already published are missing on stardiscovery.ai: " + ", ".join(lost))
    new = [r for r in site_rows if r["gaia_dr3"] not in known]
    if not new:
        print("no new stars", file=sys.stderr)
        return
    ids = [r["gaia_dr3"] for r in new]
    if len(set(ids)) != len(ids):
        sys.exit("a new star appears twice in stars.csv on stardiscovery.ai")
    if len(new) > MAX_NEW:
        sys.exit(f"{len(new)} new stars at once, more than {MAX_NEW}; a person should look first")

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
    total = len(rows) + len(new)
    today = long_date(datetime.datetime.now(datetime.timezone.utc).date())

    os.makedirs(os.path.join(HERE, "phase_plots"), exist_ok=True)
    for name, data in got.items():
        with open(os.path.join(HERE, "phase_plots", name), "wb") as fh:
            fh.write(data)
    eol = "\r\n" if "\r\n" in text else "\n"
    with open(path, "a", encoding="utf-8", newline="") as fh:
        if text and not text.endswith("\n"):
            fh.write(eol)
        csv.DictWriter(fh, fieldnames=cols, lineterminator=eol).writerows(new)

    z["version"] = str(version)
    z["description"] = DESCRIPTION.format(version=version, date=today, total=total, new=len(new))
    with open(zpath, "w", encoding="utf-8") as fh:
        json.dump(z, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    with open(readme_path, "w", encoding="utf-8") as fh:
        fh.write(readme.replace(MARK, f"- Version {version}, {today}: {total} stars, {len(new)} new.\n{MARK}", 1))

    word = "star" if len(new) == 1 else "stars"
    notes = [f"{len(new)} new eclipsing binary {word}, {total} in the catalogue.", "",
             "| No. | Gaia DR3 | TIC | Type | Period (days) | Found |", "|---|---|---|---|---|---|"]
    notes += [f"| {r['registry_no'] or '-'} | {r['gaia_dr3']} | {r['tic']} | {r['type']} | {r['period_d']} | {r['found']} |"
              for r in new]
    notes += ["", "Zenodo archives this release with its own DOI."]
    with open(a.notes, "w", encoding="utf-8") as fh:
        fh.write("\n".join(notes) + "\n")
    print(f"version={version}")


if __name__ == "__main__":
    main()
