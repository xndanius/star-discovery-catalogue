# Eclipsing binary stars found in TESS full-frame images

Star Discovery AI · https://stardiscovery.ai/

This repository is the catalogue of eclipsing binary stars found by Star Discovery AI, an automated search of
NASA TESS data. Since version 8 it has two tables:

- **stars.csv**: the stars for which we found no earlier report. Before a star is listed here we look for any earlier
  record of its signal. We cannot read every list, so this does not prove that we were first.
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
- Version 13, 24 December 2026: 57 stars, 0 new, 2 moved to found_earlier_by_others.csv; found_earlier_by_others.csv: 185 stars; eclipse depths of 16 stars corrected.
- Version 14, 26 December 2026: 34 stars, 0 new, 23 moved to found_earlier_by_others.csv; found_earlier_by_others.csv: 208 stars.
<!-- The daily job adds each new version above this line. -->

## Corrections in version 14 (26 December 2026)
1. **Twenty-three stars move from stars.csv to found_earlier_by_others.csv.** Others had them in public tables before we published them, and we had missed it. Earlier versions listed them among the stars we found first; that was wrong. We found them on our own, but the credit for the first record belongs to the authors below. The measurements do not change.

| No. | Gaia DR3 | First recorded by | Public since | What they recorded | Their period |
|---|---|---|---|---|---|
| 0006 | 3188917632784863744 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V70350) | theirs is 4/3 of ours; the eclipse is as deep |
| 0013 | 2983560815273107584 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.15170770) | 7 April 2025 | computer class: eclipsing (0.52, the higher of its two methods), variable (0.74), without our period | another one |
| 0015 | 1715620803736846848 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.18891510) | 6 March 2026 | a period only; not called eclipsing | same period |
| 0016 | 1072206772624577920 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.10903800) | 1 April 2024 | a period only; not called variable (0.19) | same period |
| 0020 | 6629225091585064576 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V72049) | theirs is 4/5 of ours; the eclipse is as deep |
| 0022 | 3190598270667556480 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V70356) | half of ours |
| 0024 | 3262262136462358784 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.13973794) | 22 October 2024 | computer class: eclipsing (0.92, the higher of its two methods), variable (0.97), without our period | another one |
| 0034 | 6185676530367474048 | Arevalo et al. 2026, classes of variable stars in ZTF (A&A 705, A247; https://arxiv.org/abs/2510.06898) | 14 September 2026 | computer class: eclipsing, type EA (probability 0.78) | none given |
| 0035 | 3496881356436258560 | Arevalo et al. 2026, classes of variable stars in ZTF (A&A 705, A247; https://arxiv.org/abs/2510.06898) | 14 September 2026 | computer class: eclipsing, type EA (probability 0.62) | none given |
| 0042 | 5567433722029931776 | Boyle, Bouma and Mann 2026, TARS rotation periods from TESS (https://doi.org/10.5281/zenodo.19917941) | 30 April 2026 | rotation period, not called eclipsing | half of ours |
| 0045 | 3568586453918704384 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.17156386) | 19 September 2025 | computer class: eclipsing (0.81, the higher of its two methods), variable (0.80), without our period | another one |
| 0048 | 3581353227025728768 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.18891510) | 6 March 2026 | computer class: eclipsing (0.71, the higher of its two methods), variable (0.99), without our period | another one |
| 0049 | 1359858221544957824 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V64287) | same period |
| 0050 | 2874147760357246592 | Olmschenk et al. 2024, short-period variables in TESS (AJ 168, 83) | 3 March 2025 | short-period variable star, not called eclipsing | half of ours |
| 0053 | 886821621759962880 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.15740806) | 25 June 2025 | computer class: variable (0.92), not called eclipsing (0.15) | same period |
| 0054 | 2917215836979195520 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.15170770) | 7 April 2025 | computer class: eclipsing (0.64, the higher of its two methods), variable (0.60), without our period | another one |
| 0055 | 898825299437623552 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V51194) | same period |
| 0056 | 6223913735147170688 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.18891510) | 6 March 2026 | computer class: eclipsing (0.89, the higher of its two methods), variable (0.92), without our period | another one |
| 0057 | 1088049670029080832 | Healy et al. 2024, SCoPe table of variable stars in ZTF (ApJS 272, 14; https://doi.org/10.5281/zenodo.15740806) | 25 June 2025 | computer class: variable (0.94), not called eclipsing (0.24) | half of ours |
| 0058 | 312335626698302976 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V95406) | same period |
| 0059 | 4569060877496060032 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V55531) | same period |
| 0062 | 897952390284225024 | Montes 2026, EMONT catalogue of eclipsing binaries (https://doi.org/10.5281/zenodo.24886983) | 7 December 2026 | automatic eclipsing-binary detection (EMONT V93830) | same period |
| 0071 | 5512773425603556096 | Kliapets et al. 2026, classes of stars in the first PLATO field (https://arxiv.org/abs/2604.12758; https://doi.org/10.5281/zenodo.20699361) | 15 June 2026 | computer class: eclipsing in 1 of 5 months of light, without our period | another one |

   The weakest cases are No. 0013, which one of SCoPe's two methods gave a chance of 52% of being eclipsing, and No. 0071, which a program called eclipsing in one of five months of light. The date is that of the first version of each table in which we found the star; EMONT and SCoPe grew from version to version.

2. **The rule.** We now count a star as recorded first by others when an earlier public table gives its period, half or twice of it, or calls it eclipsing, even if only a computer program did. That includes the class tables of SCoPe, ZTF, the first PLATO field, TARS and EMONT, which our first checks had left out.

3. **The words.** This catalogue no longer says that we found a star first. For the 34 stars in stars.csv we found no earlier report. We could not read everything. Not read: the NASA ADS paper search, the ExoFOP site itself (we read public copies of 8 and 24 December 2026), the NASA Exoplanet Archive, VarWISE and OpenOrbit. Read only in part: about 380 Zenodo files that were refused to our program, and very large files of light curves, models and pictures. An earlier record could still turn up there.

4. **The count.** Of the 72 numbered stars, 37 were recorded first by others, and for 35 we know of no earlier record of the eclipses. stars.csv has 34 of these, because No. 0046 has stood in found_earlier_by_others.csv since version 9: others had flagged it as variable before us, without its period. One of SCoPe's two methods gave it an even chance (0.50) of being eclipsing, so it sits just at the limit of the rule above.

5. The credit for the first record of No. 0041 (Gaia DR3 5476752668764666112) changes from Planodia (27 October 2026) to Kliapets et al. 2026 (https://doi.org/10.5281/zenodo.20699361, 15 June 2026), whose program classed it as eclipsing in all 20 months of light.

## Corrections in version 13 (24 December 2026)
1. The eclipse depths of 16 stars are corrected. Nos. 0008, 0009, 0010 and 0021 are no longer in stars.csv; their depths stood in earlier versions up to 7.

| No. | Gaia DR3 | Main eclipse, before (%) | Main eclipse, now (%) | Second, before (%) | Second, now (%) |
|---|---|---|---|---|---|
| 0007 | 3230157943120758784 | 2.5 | 3.6 ± 0.3 | - | - |
| 0008 | 5093360317138750848 | 3.7 | 5.7 ± 0.5 | - | - |
| 0009 | 2458601050174356608 | 1.6 | 2.3 ± 0.2 | - | - |
| 0010 | 2381879327811073408 | 4.1 | 3.0 ± 0.3 | 1.1 | 0.7 ± 0.2 |
| 0011 | 3233132740549182080 | 4.2 | 7.5 ± 0.6 | - | - |
| 0014 | 2260418855273395328 | 18.4 | 15 ± 2 | 5.9 | 4.3 ± 0.7 |
| 0015 | 1715620803736846848 | 4.3 | 5.6 ± 0.5 | 2.6 | 2.0 ± 0.3 |
| 0016 | 1072206772624577920 | 11.9 | 9 ± 1 | 11.8 | 8.6 ± 0.9 |
| 0018 | 6517499866796666624 | 33.3 | 50 (47-50) | 33.0 | 48 (45-50) |
| 0021 | 2384348487329939712 | 2.0 | 2.7 ± 0.2 | 0.65 | 1.0 ± 0.1 |
| 0024 | 3262262136462358784 | 16.0 | 24.5 ± 2 | 10.8 | 20 ± 1.5 |
| 0033 | 6185161546608438528 | 59.2 | 53 ± 4 | 45.6 | 38 ± 4 |
| 0050 | 2874147760357246592 | 5.4 | 8.1 ± 0.6 | 5.0 | 8.0 ± 0.6 |
| 0051 | 498878391511605632 | 4.9 | 3.8 ± 0.4 | - | - |
| 0055 | 898825299437623552 | 31.7 | 37 ± 4 | 28.9 | 34.5 ± 3 |
| 0058 | 312335626698302976 | 60.2 | 49 ± 4 | 37.3 | 30 ± 3 |

**Why.** Most of the first depths came from one of the two TGLC light curves of each star, the one made by fitting star images (PSF), usually from one or two TESS sectors. In single sectors its brightness scale is often off by about 20%. We measured every TESS visit we had on file in four light curves: both TGLC light curves and two of our own from the TESS images. One eclipse shape per star was fitted to all of them, with the blurring by the exposure time removed. Where Gaia DR4 or ZTF caught eclipses, we compared with them too. The overall brightness scale is good to about 7%. The periods stand. We found no real change of depth in any of these stars.

2. Two remarks change with the depths. The companion of No. 0051 is about 1.1 times the size of Jupiter (before: 1.3). The two stars of No. 0058 are no longer said to be nearly equal in size: their depths add up to about 79%, not 97%.

3. **Which star is eclipsed.** For four entries the light we measure is a blend, and the eclipses probably do not belong to the bright star that we named. In ordinary pairs ZTF sees almost the same depth as TESS; in these four the eclipses are much shallower in green and red light.
- No. 0057 (Gaia DR3 1088049670029080832): **not the named star.** It stays steady in Gaia's sharp G images through 14 visits during eclipses, while Gaia's red channel, which takes in the surroundings, dims. The source is probably Gaia DR4 1088049670031227520, 0.39 arcsec away. We are not sure: it looks slightly too faint for the full depth. Our earlier remark that this star is too faint to make the eclipses is withdrawn. The depths of 3.7% and 2.8% stand.
- No. 0015 (Gaia DR3 1715620803736846848): very probably Gaia DR4 1715620808034114048, 0.34 arcsec away. That star was fainter at all three Gaia visits during eclipses, by about a quarter to nearly a half. The named star stays steady in Gaia's sharp images.
- No. 0008 (Gaia DR3 5093360317138750848): probably a close pair of small red stars. Gaia DR4 gives the named star a 625-day orbit with a companion of about 0.8 solar masses, which could be that pair. A planet is therefore unlikely, and we withdraw the companion size of at least 1.2 Jupiters. The period would be twice as long if the two red stars hide each other alike.
- No. 0050 (Gaia DR3 2874147760357246592): probably a redder, fainter pair beside a brighter third star. This rests on the colour of the eclipses and on Gaia's poor position fit; no separate star is seen.

4. The phase plots of the 16 stars are redrawn from the TGLC aperture light curve on the corrected scale. They look slightly shallower than the listed depths, because each TESS image adds up 30 minutes of light.

5. Nos. 0068 and 0069 move from stars.csv to found_earlier_by_others.csv. The automatic catalogue of IJspeert et al. (2024, A&A 691, A242; 19 November 2024) already listed both as eclipsing binaries, about two years before us. The same catalogue had also listed Nos. 0021, 0027 and 0028, so found_earlier_by_others.csv now names it as their first record.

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
3. We look for an earlier record of the signal. We check the AAVSO Variable Star Index (VSX), the Gaia DR3 and DR4
   variability tables, the TESS eclipsing-binary catalogues (Prsa et al. 2022 and the live Villanova catalogue;
   Kostov et al. 2025; Liu et al. 2026), the ASAS-SN, ZTF, ATLAS, OGLE, CRTS and WISE variable-star lists, SIMBAD,
   NASA's TESS Objects of Interest and community candidates, NASA's TESS transit-search events, the T16 Planet Hunt
   (Roth et al. 2026), RAVEN (Lafarga et al. 2026), Planodia, Eclipses by Appointment and the Skydex findings, and since
   version 14 also EMONT, SCoPe, TARS, PRIMVS, the class tables of ZTF, ALeRCE and the first PLATO field, the OGLE
   collection of November 2026 and public works on Zenodo and GitHub: by the star's names and position, and in the transit-search lists also under every TESS star within 63 arcseconds, at the
   period and its small multiples. A star with any earlier record goes to found_earlier_by_others.csv. What we could not
   read is named under "Corrections in version 14".
4. The odd and even eclipses are compared. Where they differ, the period is twice the spacing of the eclipses.
   A second eclipse is searched at every phase. Where none is seen, the period given is the spacing of the eclipses.

## Columns of stars.csv
registry_no (the star's number at Star Discovery AI), gaia_dr3, tic, remark;
ra_deg, dec_deg (Gaia DR3, ICRS) and ra_hms, dec_dms; type (EA: Algol type, EB: beta Lyrae type);
period_d; epoch_min_bjd (time of primary minimum, BJD_TDB); eclipse_duration_d and _pct; depth1, depth2 (fraction of
the light lost at primary and secondary minimum, TESS band, with the blurring by the exposure time removed); phase2 (phase of the secondary minimum);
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
Discoverer and author: Danielius Stasiulis. Search: Star Discovery AI, an automated search of NASA TESS data
(https://stardiscovery.ai/).
Earlier records: the authors and projects named in found_earlier_by_others.csv.
Data: NASA TESS (MAST, TESScut, TGLC light curves, Han & Brandt 2023), ESA Gaia DR3 and DR4.
Licence: CC BY 4.0 (see LICENSE).
