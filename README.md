# Eclipsing binary stars found in TESS full-frame images

Star Discovery AI · https://stardiscovery.ai/

This repository is the catalogue of eclipsing binary stars found by Star Discovery AI, an automated search of
NASA TESS data. Since version 8 it has two tables:

- **stars.csv**: the stars we found first. Before a star is listed here we look for any earlier record of its
  signal, and we found none.
- **found_earlier_by_others.csv**: stars our search found on its own, but that someone else recorded first: who
  was first, when, what they recorded, and how much earlier than us.

Every release is archived on Zenodo with its own DOI. A job runs once a day: when new stars have passed their checks
and are published on stardiscovery.ai, it adds them here and makes a release.

## Versions
- Version 1, 12 December 2026: 12 stars, archived on Zenodo before this repository existed: https://doi.org/10.5281/zenodo.25124032
- Version 2, 12 December 2026: 14 stars, 2 new.
- Version 3, 13 December 2026: 17 stars, 3 new.
- Version 4, 13 December 2026: 23 stars, 6 new.
- Version 5, 13 December 2026: 27 stars, 4 new.
- Version 6, 13 December 2026: 30 stars, 3 new.
- Version 7, 14 December 2026: 43 stars, 13 new.
- Version 8, 15 December 2026: 37 stars, 7 new, 13 moved to found_earlier_by_others.csv; found_earlier_by_others.csv: 174 stars.
- Version 9, 16 December 2026: 36 stars, 0 new, 1 moved to found_earlier_by_others.csv; found_earlier_by_others.csv: 175 stars.
- Version 10, 16 December 2026: 54 stars, 18 new; found_earlier_by_others.csv: 178 stars.
- Version 11, 17 December 2026: 59 stars, 5 new; found_earlier_by_others.csv: 181 stars.
- Version 12, 17 December 2026: 59 stars, 0 new; found_earlier_by_others.csv: 183 stars.
<!-- The daily job adds each new version above this line. -->

## Corrections in version 8 (15 December 2026)
1. Thirteen stars move from stars.csv to found_earlier_by_others.csv, because an earlier record of their signal turned
   up after we published them. Nos. 0004, 0008, 0009, 0025 and 0026: TESS planet candidates in the T16 Planet Hunt
   (Roth et al. 2026, ApJS 284, 19; arXiv 20 April 2026). No. 0017: a transit-like signal found by NASA's TESS pipeline
   in 2020, at half our period, and a T16 candidate. No. 0010: RAVEN (Lafarga et al. 2026, arXiv 23 March 2026) lists
   its signal under a brighter star 14 arcseconds away; our pixel analysis puts the eclipses on No. 0010. No. 0021: a
   catalogue of gamma Doradus stars (Zenodo, 26 October 2026) and Planodia, a volunteer transit search (Zenodo,
   27 October 2026). Nos. 0027, 0028, 0029 and 0041, and Gaia DR3 3240181052462873856: Planodia (27 October 2026);
   the last also Eclipses by Appointment (October 2026). Their rows, with our measurements, are kept in
   found_earlier_by_others.csv and in the earlier versions on Zenodo.
2. Periods and epochs of Nos. 0001, 0003, 0005, 0006, 0007, 0011, 0012, 0013, 0014, 0015, 0016, 0019 and 0020 are
   refitted over every TESS sector with a light curve, with the cycle count chosen by the likelihood of the joint fit;
   the first values came from fewer data. The remarks of these stars, and of Nos. 0002 (period uncertain, between about
   11.70 and 11.76 days) and 0033 (the two depths add to more than 100%, so the light curve is diluted or the depths
   uncertain), say so.
3. The checks below now include the search for earlier records (point 3). The earlier text said that each star was
   not reported as variable in the listed catalogues; for the thirteen stars above, records outside those catalogues
   turned up later.

## What this is
Each star in stars.csv is an eclipsing binary: two stars that pass in front of each other, so the light we receive
dips at regular intervals. We find the eclipses in NASA TESS full-frame images with an automated search of millions
of stars, and each candidate then goes through the checks below.

## How each star was checked
1. The eclipses repeat with one period and are seen in the star's own pixels (a difference-image centroid test; for a
   close neighbour, a fit of both stars' images). Where TESS observed the star in other sectors, the eclipses are seen
   there too, and the period is fitted over all of them.
2. No brighter star lies close enough to cause them (Gaia DR3 and DR4, 30 arcseconds), or its own light curve shows
   no eclipse. Gaia DR4 sources that split the star are checked too.
3. Nobody recorded the signal before us. We check the AAVSO Variable Star Index (VSX), the Gaia DR3 and DR4
   variability tables, the TESS eclipsing-binary catalogues (Prsa et al. 2022 and the live Villanova catalogue;
   Kostov et al. 2025; Liu et al. 2026), the ASAS-SN, ZTF, ATLAS, OGLE, CRTS and WISE variable-star lists, SIMBAD,
   NASA's TESS Objects of Interest and community candidates, NASA's TESS transit-search events, the T16 Planet Hunt
   (Roth et al. 2026), RAVEN (Lafarga et al. 2026), Planodia, Eclipses by Appointment and the Skydex findings: by the
   star's names and position, and in the transit-search lists also under every TESS star within 63 arcseconds, at the
   period and its small multiples. A star with any earlier record goes to found_earlier_by_others.csv.
4. The odd and even eclipses are compared. Where they differ, the period is twice the spacing of the eclipses.
   A second eclipse is searched at every phase. Where none is seen, the period given is the spacing of the eclipses.

## Columns of stars.csv
registry_no (the star's number at Star Discovery AI), gaia_dr3, tic, remark;
ra_deg, dec_deg (Gaia DR3, ICRS) and ra_hms, dec_dms; type (EA: Algol type, EB: beta Lyrae type);
period_d; epoch_min_bjd (time of primary minimum, BJD_TDB); eclipse_duration_d and _pct; depth1, depth2 (fraction of
the light lost at primary and secondary minimum, TESS band); phase2 (phase of the secondary minimum);
tmag_max, tmag_min1, tmag_min2 (TESS magnitudes); gaia_g; tess_sector; found (date); registry_page (the star's page).

Stars are only ever added to stars.csv. A star leaves it only when an earlier record of its signal turns up; it then
moves to found_earlier_by_others.csv, and the release notes say so.

## Columns of found_earlier_by_others.csv
group ("checked by hand": checked like the stars in stars.csv; "found automatically": passed every automatic test of
the search and its pixel test, then set aside without a check by hand because Kostov et al. 2025 or the TEQUILA
catalogue list the star); registry_no (our number, if the star was listed); gaia_dr3, tic, ra_deg, dec_deg, tmag;
our_period_d, our_found (date our search found it); first_record_by, reference, first_record_date, date_precision
(day, month or year), first_record_date_text; what_they_recorded, their_period_d, period_comparison (ours against
theirs), on_star (the star itself, or the neighbour the signal was listed under); lead_days and they_were_first_by
(how much earlier than our find their record is); other_records; what_we_add.

## Phase plots
phase_plots/phase_&lt;no&gt;.png: the TESS light curve of each star folded at its period, primary minimum at phase 0
(for a star without a registry number, the file is named after its Gaia DR3 number).

## Credit
Discoverer and author: Star Discovery AI, an automated search of NASA TESS data (https://stardiscovery.ai/).
Earlier records: the authors and projects named in found_earlier_by_others.csv.
Data: NASA TESS (MAST, TESScut, TGLC light curves, Han & Brandt 2023), ESA Gaia DR3 and DR4.
Licence: CC BY 4.0 (see LICENSE).
