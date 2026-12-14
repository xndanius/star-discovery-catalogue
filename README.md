# New eclipsing binary stars found in TESS full-frame images

Star Discovery AI · https://stardiscovery.ai/

This repository is the catalogue of new eclipsing binary stars found by Star Discovery AI, an automated search of
NASA TESS data. Every release is archived on Zenodo with its own DOI. A job runs once a day: when new stars have
passed their checks and are published on stardiscovery.ai, it adds them here and makes a release.

## Versions
- Version 1, 12 December 2026: 12 stars, archived on Zenodo before this repository existed: https://doi.org/10.5281/zenodo.25124032
- Version 2, 12 December 2026: 14 stars, 2 new.
- Version 3, 13 December 2026: 17 stars, 3 new.
- Version 4, 13 December 2026: 23 stars, 6 new.
- Version 5, 13 December 2026: 27 stars, 4 new.
- Version 6, 13 December 2026: 30 stars, 3 new.
- Version 7, 14 December 2026: 43 stars, 13 new.
<!-- The daily job adds each new version above this line. -->

## What this is
Each star in stars.csv is an eclipsing binary: two stars that pass in front of each other, so the light we receive
dips at regular intervals. We find the eclipses in NASA TESS full-frame images with an automated search of millions
of stars, and each candidate then goes through the checks below. The first 12 stars came from a search of
3,384,988 stars in TESS sectors 1 to 5 (cameras 1 and 2). One of them, Gaia DR3 3240181052462873856, was already
known as a spectroscopic binary from Gaia DR3; its eclipses are new.

## How each star was checked
1. The eclipses repeat with one period and are seen in the star's own pixels (a difference-image centroid test).
   Where TESS observed the star again in a later sector, the same eclipses are seen there too.
2. No brighter star lies close enough to cause them (Gaia DR3, 30 arcseconds). Where one does, its own light curve
   must show no eclipse, as for No. 0010: a star ten times brighter lies 14 arcseconds away.
3. The star is not reported as variable in the AAVSO Variable Star Index (VSX), the Gaia DR3 variability tables,
   the TESS eclipsing binary catalogue (Prsa et al. 2022), the ASAS-SN, ZTF, ATLAS, CRTS and WISE variable star lists (via VizieR),
   SIMBAD, or the TESS Objects of Interest list, within 20 arcseconds.
4. The odd and even eclipses are compared. Where they differ, the period is twice the spacing of the eclipses
   (No. 0005). Where no second eclipse is seen, the period given is the spacing of the eclipses.

## Columns of stars.csv
registry_no (the star's number at Star Discovery AI; empty for a star already known as a binary), gaia_dr3, tic, remark;
ra_deg, dec_deg (Gaia DR3, ICRS) and ra_hms, dec_dms; type (EA: Algol type, EB: beta Lyrae type);
period_d; epoch_min_bjd (time of primary minimum, BJD_TDB); eclipse_duration_d and _pct; depth1, depth2 (fraction of
the light lost at primary and secondary minimum, TESS band); phase2 (phase of the secondary minimum);
tmag_max, tmag_min1, tmag_min2 (TESS magnitudes); gaia_g; tess_sector; found (date); registry_page (the star's page).

Stars are only ever added. A star already published keeps its row as it is.

## Phase plots
phase_plots/phase_&lt;no&gt;.png: the TESS light curve of each star folded at its period, primary minimum at phase 0
(for a star already known as a binary, the file is named after its Gaia DR3 number).

## Credit
Discoverer and author: Star Discovery AI, an automated search of NASA TESS data (https://stardiscovery.ai/).
Data: NASA TESS (MAST, TESScut, TGLC light curves, Han & Brandt 2023), ESA Gaia DR3.
Licence: CC BY 4.0 (see LICENSE).
