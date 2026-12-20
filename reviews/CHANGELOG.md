# Changes

## 2027.8.0 (2026-12-20)

The course text promises only what the course has. No lab computation, data file, practice question or answer key changed.

- Removed: the supervised entry quiz and exit check, which the course does not contain, from the README, the prerequisites, the pre-work notebook, the tutor instruction, the assistant table of day 1 and the notes of the capstone day.
- Changed, marks: the 20% of the removed check is shared between the other two parts. The capstone repository counts 75% (was 60%) and the live defence 25% (was 20%). The points inside the rubric are unchanged.
- Changed, passing: 70% overall and at least 60% on the capstone rubric.
- Kept: the pre-work notebook with its self-check, the follow-up task, and the first draft of every chart reading without an assistant.

## 2027.7.0 (2026-12-20)

- Corrected after a check of every figure against the labs and the data. Slides: arrivals rise about 50% from May to July, not 30% (`seasonal-profile`); on the crowded chart two lines, Asia and Europe, share the bottom sixth (`crowded-chart`, and the notes of `free-scales`); it is the first five Okabe-Ito colours that keep every pair above 18 (`colour-vision`); the capstone plan has three to five questions, as its README says (`next`); two picture descriptions now match their charts (`free-scales`, `points-with-intervals`).
- Notes: Europe has 2,212 stays with a known length (`density-and-small-groups`); `resolve_scale` before `.facet()` raises an error (`lab-3-2`).
- Labs, text only: spend is missing in about 6% of stays (1.2); the two lines of the crowded chart (3.2); a trend of about 7% a year in the example reading (3.3, with its stored text); the guided-visit difference was not one of the board's three patterns (4.2); three to five questions (4.4). Sources, notebooks and solutions changed together.
- Answer key text: mean nights 11.26 with the 999s; the capstone files hold 150 events entered twice under a new key and about 240 missing values. README: outcome LO7 added to the table.
- Bank: the stem of `q-plan-03` and one option of `q-chance-01` reworded, so that only the keyed answer is right.
- Unchanged: every slide id, checkpoint, key, outcome, lab computation, check and data file.

## 2027.6.0 (2026-12-20)

- Notes: on `stable-segments` (day 4, session 4) the question to the room now fits the numbers on the slide: k = 4 gives the same sizes from most seeds, not from every seed, and seed 2 breaks the pattern. The slide itself is unchanged.
- Unchanged: every slide, checkpoint key and answer, outcome, lab and practice question.

## 2027.5.0 (2026-12-16)

- Pacing (the teaching standard of 15 Dec 2026). Every day stands alone: Day 1 opens with a refresher of the median, the quartiles, the standard deviation and the histogram (new slide `course-assumes`) and the course map (new slide `course-map`); Day 2 recaps the join and the correlation coefficient; Day 4 recaps the permutation test, the p-value, the bootstrap and its interval on `which-rule`, and the standard error on `count-the-comparisons`. `mean-follows-tail` now recaps the mean and the median on the slide; DS-201 is named in the notes only.
- Terms: 50 terms are introduced where the room first meets them, each marked with `<dfn>` and listed in `"terms"` in course.json; no kicker, heading or breadcrumb names a term before it is defined. New definitions include exposure (`map-of-rates`), Simpson's paradox (`weighted-average`), free and shared scales, the dual-axis chart, colour-vision deficiency, standardising, the elbow and the silhouette.
- Reveals: content slides show their points in the order they are spoken. Where the room is asked to predict, the heading no longer gives the answer (for example `unit-of-observation`, `counts-rank-size`, `crowded-chart`, `colour-vision`, `weekend-gap`, `count-the-comparisons`), and a figure whose title states the result appears after the question (`weekend-gap`, `count-the-comparisons`, `simulate-the-search`, `choose-k`; on `free-scales` the figure is now `d3_2_free.svg`, the same chart with a neutral title). The six faults of day 3 show the published chart first and the repair on the next step.
- Kickers name the idea of the slide, not the lab step; lab steps moved to the speaker notes. Every slide's notes say what each step shows.
- Moved: `log-scale` now comes before `iqr-flags` (day 1, session 4), so the riyal and log limits follow the log scale.
- Reworded: in the day 3 review a distractor no longer uses the term p-value before Day 4 (key unchanged); `distance-is-units` reads "Share of the squared distance"; the day 4 session 1 summary in course.json, the pre-work notebook and lab 4.1 no longer presume DS-201 (three lines each in the source, the notebook and the solution, regenerated with `py2nb.py`; no code or check changed).
- Unchanged: every slide id, checkpoint key and answer, outcome, lab check and practice question.

## 2027.4.0 (2026-12-15)

- Day 1, session 4: `mean-follows-tail` now recalls DS-201 on the slide, the course that teaches the mean and the median in full; the slide keeps its reading of four shapes.
- Bank: `q-log-01`, an exam-style practice question on a log scale and a typical value for a long-tailed variable that grows by multiplying (day 1, session 4, `log-scale`).

## 2027.3.0 (2026-12-15)

- Case names (rule: no invented proper names for case organisations): the case organisation is now "a regional tourism board" (Arabic «مجلس إقليمي للسياحة»), the origin market of the board's own region is "This region" («هذه المنطقة») and its fort site "Upland Fort" («قلعة المرتفعات»); the three capstone organisations are "a museums network", "a municipal parks department" and "a group of driving schools", with the files `museums.csv`, `parks.csv` and `driving_schools.csv`; the tutor instruction no longer gives the tutor a name. The helper module is now `tourism.py`. The data was regenerated from the same seed: every value is unchanged, only the labels.
- Replaced: day 4, session 4 "A report that reruns" with "Segments without labels" (new outcome LO7). Reproducible reports are taught in FN-102 and DS-206, which every participant meets; the capstone still asks for a report that reruns, and its README now points to that approach. New slides `who-is-coming`, `distance-is-units`, `scale-first`, `choose-k`, `stable-segments`, `profile-segments`, `kmeans-always-answers` and the checkpoint `check-segments`; new lab 4.4 `D4_4_visitor_segments` on a new seeded table, `labs/data/pass_holders.csv` (4,000 visitor-pass holders, four planted segments; its own random generator, so no other file changed). scikit-learn joins the lab dependencies. Removed: the old lab 4.4, `labs/report/`, `U.render_report` and the slides `what-reruns-means`, `two-renders-differ`, `stale-cache` and `writing-for-the-director` (writing for a non-specialist reader is DS-308's). `findings-table` moved to the end of session 3; `capstone-briefing` now follows lab 4.4.
- Added: `iqr-flags` (day 1, session 4: the 1.5 × IQR rule on the riyal and the log scale), `correlation-is-straight` (day 2, session 1: a strong curved relation with a correlation near zero), `decoration-and-3d` (day 3, session 3) and `diverging-scale` (day 3, session 4: the excess over the seasonal baseline on a scale centred on zero). Sorted bars are now on `channels-ranked`, and the box-plot whisker rule on `box-plot`. Numbers and figures from `labs/_tools/slide_figures.py`.
- Tightened: on-slide text of days 1, 2 and 4 to bring each day within 1,900 to 2,600 words (details moved to the speaker notes, nothing removed from the notes).
- Bank: retired `q-report-01`, `q-report-02`, `q-report-04` and `q-report-05` (removed session); `q-report-03` now belongs to session 3. Added twenty exam-style practice questions, one per session and four more, two of them with two right answers.
- Sources: scikit-learn (k-means, StandardScaler, silhouette), Rousseeuw (1987), Anscombe (1973), Wilke on 3D charts and the NIST/SEMATECH handbook on box-plot fences.
- Review fixes: the mean silhouette at k = 4 is 0.57 (0.5747), not 0.58, on `choose-k` (text and figure description) and in the lab 4.4 checkpoint.
- Review fixes: in six practice items (`q-colour-02`, `q-chance-02`, `q-report-03`, `q-trap-03`, `q-uncert-02`, `q-uncert-03`) one wrong option now carries more detail, so the right answer is no longer the longest option; every key is unchanged.
- Review fixes (glossary): the Arabic source line of the bilingual chart says «بيانات مصطنعة» for synthetic data, the SDAIA dictionary's term, in `prepare_data.py` and `labs/data/labels.json`; the data was regenerated from the same seed and no other file changed.

## 2027.2.0 (2026-11-24)

- Added: two slides on maps coloured by count against maps coloured by a rate on the exposure, `map-of-counts` and `map-of-rates` (day 2, session 2), with their figures and the script that computes them (`labs/_tools/d2_2_map_exposure.py`).
- Added: a session outcome for the same idea, and a practice question, `q-rate-04`.
- Tightened: the notes of `choose-a-denominator`, `two-rankings` and `withheld-is-not-hidden` (day 2).
