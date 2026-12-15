# Changes

## 2027.3.0 (2026-12-15)

- Case names (rule: no invented proper names for case organisations): the case organisation is now "a regional tourism board" (Arabic «مجلس إقليمي للسياحة»), the origin market of the board's own region is "This region" («هذه المنطقة») and its fort site "Upland Fort" («قلعة المرتفعات»); the three capstone organisations are "a museums network", "a municipal parks department" and "a group of driving schools", with the files `museums.csv`, `parks.csv` and `driving_schools.csv`; the tutor instruction no longer gives the tutor a name. The helper module is now `tourism.py`. The data was regenerated from the same seed: every value is unchanged, only the labels.
- Replaced: day 4, session 4 "A report that reruns" with "Segments without labels" (new outcome LO7). Reproducible reports are taught in FN-102 and DS-206, which every participant meets; the capstone still asks for a report that reruns, and its README now points to that approach. New slides `who-is-coming`, `distance-is-units`, `scale-first`, `choose-k`, `stable-segments`, `profile-segments`, `kmeans-always-answers` and the checkpoint `check-segments`; new lab 4.4 `D4_4_visitor_segments` on a new seeded table, `labs/data/pass_holders.csv` (4,000 visitor-pass holders, four planted segments; its own random generator, so no other file changed). scikit-learn joins the lab dependencies. Removed: the old lab 4.4, `labs/report/`, `U.render_report` and the slides `what-reruns-means`, `two-renders-differ`, `stale-cache` and `writing-for-the-director` (writing for a non-specialist reader is DS-308's). `findings-table` moved to the end of session 3; `capstone-briefing` now follows lab 4.4.
- Added: `iqr-flags` (day 1, session 4: the 1.5 × IQR rule on the riyal and the log scale), `correlation-is-straight` (day 2, session 1: a strong curved relation with a correlation near zero), `decoration-and-3d` (day 3, session 3) and `diverging-scale` (day 3, session 4: the excess over the seasonal baseline on a scale centred on zero). Sorted bars are now on `channels-ranked`, and the box-plot whisker rule on `box-plot`. Numbers and figures from `labs/_tools/slide_figures.py`.
- Tightened: on-slide text of days 1, 2 and 4 to bring each day within 1,900 to 2,600 words (details moved to the speaker notes, nothing removed from the notes).
- Bank: retired `q-report-01`, `q-report-02`, `q-report-04` and `q-report-05` (removed session); `q-report-03` now belongs to session 3. Added twenty exam-style practice questions, one per session and four more, two of them with two right answers.
- Sources: scikit-learn (k-means, StandardScaler, silhouette), Rousseeuw (1987), Anscombe (1973), Wilke on 3D charts and the NIST/SEMATECH handbook on box-plot fences.
- Review fixes: the mean silhouette at k = 4 is 0.57 (0.5747), not 0.58, on `choose-k` (text and figure description) and in the lab 4.4 checkpoint.

## 2027.2.0 (2026-11-24)

- Added: two slides on maps coloured by count against maps coloured by a rate on the exposure, `map-of-counts` and `map-of-rates` (day 2, session 2), with their figures and the script that computes them (`labs/_tools/d2_2_map_exposure.py`).
- Added: a session outcome for the same idea, and a practice question, `q-rate-04`.
- Tightened: the notes of `choose-a-denominator`, `two-rankings` and `withheld-is-not-hidden` (day 2).
