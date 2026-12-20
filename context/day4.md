---
course: "Exploratory Analysis and Visualisation"
code: "DS-203"
version: "2027.7.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-203/slides/day4.html"
---

# Exploratory Analysis and Visualisation

## Day 4: Check and segment

Which patterns survive a chance check, how to draw what is not known, and segments found without labels

#### [day4#title] Check and segment

*SDAIA Academy · Exploratory Analysis and Visualisation*

Day 4: Which patterns survive a chance check, how to draw what is not known, and segments found without labels

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-203

#### [day4#agenda] Check and segment

*Today*

- **Session 1 · Could it be chance**: Two chance checks, recapped and applied to patterns found by exploring: which check for which pattern, and what to do with the result
- **Session 2 · Showing uncertainty**: Drawing uncertainty: interval marks, what a bar hides, and captions that say what the interval is
- **Session 3 · The traps of exploring**: Why the best of many comparisons looks real, how to count the comparisons made, and what turns an exploratory finding into a confirmed one
- **Session 4 · Segments without labels**: Segmentation without labels: k-means after a log and standardising, choosing k with the elbow, the silhouette and stability, and profiling segments by behaviour

#### [day4#review-day-3] Where may this axis start?

*Review · Day 3*

**Question:** A service desk's monthly response time moved between 41 and 46 minutes over two years. The changes must be visible. Which chart is honest?

- A. Bars, with the y axis from 40 to 47 minutes
- B. Bars, with the y axis from 0 to 50 minutes
- C. A line with points, y axis from 40 to 47, range stated in the title
- D. A filled area, with the y axis from 40 to 47 minutes

### Session 1: Could it be chance

#### [day4#s1] Could it be chance

*Session 1*

- Choose shuffling for a gap between groups and resampling for an interval
- Resample the unit that was sampled, here the week
- Decide to report, qualify or drop a pattern and give the reason

Course map: Day 4 of 4, session 1 of 4

#### [day4#three-patterns] Three patterns, and three decisions open for each

*What the board wants to announce*

- **The weekend.** "Weekend visitors are more satisfied than weekday visitors."
- **Sites and hotels.** "When the sites are busy, the hotels fill."
- **The Honey Museum.** "At the Honey Museum, weekend visitors were far more satisfied in 2025."

| Decision | Meaning |
| --- | --- |
| **Report** | the pattern stands and matters |
| **Qualify** | it stands, with a stated limit |
| **Drop** | the data does not support announcing it |

#### [day4#which-rule] Which check answers which question?

*Two chance checks*

> **Recap.** A permutation test shuffles the group labels and recomputes the gap, many times. Its p-value is the share of shuffled gaps at least as far from zero as the observed one.

It asks: could this gap arise if the label meant nothing?

> **Recap.** The bootstrap resamples: it draws the units again with replacement and recomputes the estimate, many times. The middle 95% of the results is a 95% interval.

It asks: how far could this estimate move with another sample?

> **New today:** applying them to patterns found by exploring.

#### [day4#weekend-gap] Could the weekend gap be chance?

*The weekend claim*

Figure: Gaps under shuffled labels; the lines mark the observed gap.

- Weekend 4.13, weekday 4.11: a gap of **+0.02**.
- Shuffled labels give a gap this large about one time in three: p-value about **0.35**.
- Decision: **drop** the claim.

#### [day4#drop-is-not-no-effect] "Drop" means "this data cannot tell", not "there is no difference"

*The sentence that goes in the report*

- **Not supported.** "The day of the week makes no difference to satisfaction."
- **Supported.** "The survey shows no clear difference between weekend and weekday visitors (gap 0.02 point, p about 0.35)."

- p about 0.35 is absence of evidence, not evidence of absence.
- To claim "no difference worth acting on", give the interval of the gap and say what size would matter.

#### [day4#resample-the-unit] Resample the unit that was sampled: here, the week

*Sites and hotels*

- **43,840 hotel-days.** Forty hotels share one day's weather and ticket total; resampled as independent, they give an interval far too narrow.
- **156 weeks.** One row per week. Draw 156 weeks with replacement, recompute the correlation, repeat 5,000 times.

```python
k = gen.integers(0, len(x), len(x))        # 156 weeks, drawn with replacement
r[i] = np.corrcoef(x[k], y[k])[0, 1]
```

> **What goes wrong:** counting rows as evidence instead of independent units.

#### [day4#correlation-interval] The weekly correlation, with its interval

*The second pattern*

- **0.70** weekly tickets and hotel occupancy
- **0.60 to 0.78** 95% bootstrap interval, 156 weeks
- **0.44** with each calendar month's mean removed

- The interval stays far from zero: weeks with busy sites do have fuller hotels.
- Part of the 0.70 is the shared season.
- Decision: **qualify**. The check answers "is it chance", never "is it cause".

#### [day4#what-a-chance-check-settles] A chance check answers one question out of four

*Before deciding*

| Question | Answered by |
| --- | --- |
| Could it be chance? | a permutation test or a bootstrap interval |
| Is it large enough to matter? | the size of the effect, in the units of the decision |
| Was it found by searching? | counting the comparisons that were made (session 3) |
| Is it the mix, the season or the measure? | the checks of Day 2 |

#### [day4#check-chance] Which procedure, on which unit?

*Checkpoint*

**Question:** A school network has test scores of 4,000 pupils in 40 schools. Twenty schools used a new timetable. The analyst wants an interval for the difference in mean score between the two groups of schools. What should be resampled?

- A. The 4,000 pupils, drawn again with replacement
- B. The timetable labels of the pupils, shuffled
- C. The 4,000 scores, drawn within each school
- D. The 40 schools, drawn again with replacement

#### [day4#lab-4-1] Chance checks on two patterns

Lab 4.1 · 25 min

Permutation-test the claimed weekend effect on satisfaction and bootstrap the correlation between weekly ticket sales and hotel occupancy; decide for each whether to report, qualify or drop it.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D4_1_chance_checks.ipynb)

- [ ] The weekend gap in satisfaction, as claimed (3 min)
- [ ] Shuffle the weekend labels: the p-value (7 min)
- [ ] Decide: report, qualify or drop (2 min)
- [ ] The correlation of weekly tickets and occupancy (3 min)
- [ ] Bootstrap the weeks: an interval (7 min)
- [ ] Decide, and write the reading (3 min)
- [ ] ✱ Stretch: Remove the season from both series and bootstrap again

### Session 2: Showing uncertainty

#### [day4#s2] Showing uncertainty

*Session 2*

- Add an interval to every estimate on a chart
- Read overlapping and separate intervals without overclaiming
- Write a caption that names the interval, the sample size and the limit

Course map: Day 4 of 4, session 2 of 4

#### [day4#what-a-bar-hides] "Terrace Farms is our best-rated site"

*The earlier report*

Figure: As published: mean satisfaction in 2025.

- Each bar is one number drawn as if it were exact.
- The bars rest on **59 to 510** responses. The chart does not say which.
- And yesterday's fault 1: bars on an axis from 3.8.

#### [day4#interval-per-site] Every estimate on a chart gets an interval

*How sure, site by site*

| Site | Responses | Mean | 95% interval |
| --- | --- | --- | --- |
| Terrace Farms | 59 | 4.24 | 4.02 to 4.44 |
| Souq Walk | 442 | 4.22 | 4.13 to 4.30 |
| Cable Car | 510 | 3.93 | 3.84 to 4.00 |
| Wadi Trail | 132 | 3.91 | 3.76 to 4.05 |

- Fewer responses, wider interval: width grows like one over the square root of n.
- The site at the top has the widest interval of all.

#### [day4#points-with-intervals] A point, a line for the interval, and n beside the name

*Drawing uncertainty*

Figure: Mean satisfaction in 2025 with 95% bootstrap intervals.

- A point is read by position, so the axis may run from 3.6 to 4.6.
- Seven of the other eight intervals overlap that of Terrace Farms.

#### [day4#reading-intervals] Overlap does not prove equality: compute the interval of the difference

*Overlap*

- Two intervals that do not overlap: the groups differ.
- Two intervals that overlap: this sample cannot order them. They may still differ.
- For a claim about two groups, resample both and take the difference each time.

- **Guided against unguided visits, 2025.** Difference in mean satisfaction: **+0.39** point, interval **+0.31 to +0.47**, from 680 guided and 1,520 unguided responses. The whole interval is far above zero: **report**.

#### [day4#marks-for-uncertainty] Uncertainty has its own marks

*Which mark for which chart*

- **Point and interval.** For a few estimates by group.
- **Band around a line.** For an estimate over time: a shaded band from the lower to the upper end at each date.
- **The data itself.** With small groups, draw every value as a faint point behind the estimate. Twelve points say "twelve" better than any interval.

> **Avoid** a bar with a whisker: readers judge by the bar. Label every interval.

#### [day4#caption-for-uncertainty] The caption names the interval, the sample and the limit

*Words for uncertainty*

**As published:** Terrace Farms is our best-rated site.

**Rewritten:** Mean satisfaction in 2025 by site with 95% bootstrap intervals. The Souq Walk (4.22, n = 442) rates above the Cable Car (3.93, n = 510); Terrace Farms' 4.24 rests on 59 responses and cannot be ranked first. The intervals show how far each mean could move with another sample of respondents; they do not correct for who chose to answer or for the mix of visitors at each site.

#### [day4#check-uncertainty] What may the report say?

*Checkpoint*

**Question:** Two call centres have mean satisfaction 4.3 (interval 4.1 to 4.5, n = 80) and 4.1 (interval 4.0 to 4.2, n = 600). The intervals overlap. Which statement is supported?

- A. The two centres deliver the same level of satisfaction
- B. This sample cannot rank them; the difference needs its own interval
- C. The first centre is better, since its mean is higher
- D. The second centre is better, since its interval is narrower

#### [day4#lab-4-2] Intervals on the satisfaction chart

Lab 4.2 · 25 min

Add intervals to the satisfaction bar chart of the earlier report, find which sites can be told apart and rewrite its caption.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D4_2_intervals_caption.ipynb)

- [ ] The chart as published, and the responses behind each bar (3 min)
- [ ] A bootstrap interval for each site (7 min)
- [ ] Points with intervals, sorted, with the sample size (7 min)
- [ ] The interval of a difference: guided against unguided visits (4 min)
- [ ] Rewrite the caption (4 min)
- [ ] ✱ Stretch: Draw the 2025 intervals by origin market inside one site

### Session 3: The traps of exploring

#### [day4#s3] The traps of exploring

*Session 3*

- Count the comparisons behind a reported pattern
- Simulate the most striking gap that chance alone produces among that many comparisons
- Mark a finding exploratory or confirmed and name the check it needs

Course map: Day 4 of 4, session 3 of 4

#### [day4#the-headline] "At the Honey Museum, weekend visitors were far more satisfied in 2025"

*A week after the weekend claim was dropped*

- **+0.30** weekend minus weekday, on a 1 to 5 scale
- **0.03** p-value by permutation, taken alone
- **167** responses: 68 weekend, 99 weekday

- It passes a chance check. It is large enough to matter.
- One question is left: **how was it found?**

#### [day4#count-the-comparisons] How many gaps were looked at?

*How it was found*

Figure: Twenty-seven points, one per site and year, showing the weekend minus weekday gap in satisfaction in standard errors, sorted: they scatter from about minus 1.5 to plus 2.2 around zero, with the Honey Museum 2025 highlighted at the top as the only one beyond 2

> **Recap.** The standard error is how far an estimate typically moves from sample to sample.

- Nine sites, three years: 27 gaps, in standard errors. One was kept, the most striking.
- 16 are above zero, 11 below.

#### [day4#at-least-one] With 27 comparisons of nothing, a "finding" is the likely outcome

*The arithmetic of many looks*

```text
# file: the chance of at least one p-value below 0.05
 1 comparison      1 - 0.95^1    =   5%
 5 comparisons     1 - 0.95^5    =  23%
27 comparisons     1 - 0.95^27   =  75%
135 comparisons    1 - 0.95^135  =  99.9%
```

- A p-value of 0.05 means: one time in twenty, nothing looks like something.
- Look twenty-seven times and it is three chances in four.

#### [day4#simulate-the-search] Check the method that was used, search included

*Simulating the search*

Figure: The most striking of 27 gaps when the labels mean nothing.

- Shuffle the weekend labels inside every site and year; keep the most striking of the 27 gaps; repeat.
- Its median is 2.3 standard errors. The headline's is 2.2.
- A gap as striking as the headline turns up in **about half** of the shuffles.

#### [day4#forking-paths] Every choice made after looking is a comparison

*Beyond 27*

- Which groups: weekend, or Friday alone, or school holidays?
- Which measure: the mean, or the share of 5s?
- Which rows: all responses, or "excluding" a bad month?
- Which period: 2025, or the last six months?

- **In the board's past report.** "Visitors who arrive on a Tuesday spend the most": spend tabulated by day, origin and purpose, and the largest cell reported.

> **No bad faith is needed:** looking until something stands out is many tests, remembered as one.

#### [day4#exploratory-or-confirmed] What makes a finding confirmed is the order of events

*Two kinds of finding*

- **Confirmed.** The question was written down **before** the data that answers it was looked at. "Guided visits are rated higher": noticed in the 2023 survey, written down, then tested once on the 2024 survey.
- **Exploratory.** The data suggested the question. "Hotels in the Ridge zone fill up before the Honey Festival": seen in a chart of 2024 while looking for something else.

- Exploratory is a label, not an insult.
- The same data cannot both suggest a pattern and confirm it.

#### [day4#from-exploratory-to-confirmed] An exploratory finding is reported with its count and its next test

*What becomes of the headline*

1. **1 · Label** "Exploratory", in the sentence itself
2. **2 · Count** how many comparisons it was chosen from
3. **3 · Write down** the question, before new data exists
4. **4 · Test once** on data that did not suggest it

> **In the report.** "Exploratory: among 27 comparisons, the most striking gap was 0.30 point at the Honey Museum in 2025; shuffled labels produce one as striking about half the time. The question will be tested once on the 2026 survey."

#### [day4#findings-table] Every finding carries its status, its check and its limit

*In every exploratory report*

| Finding | Status | Check | Limit |
| --- | --- | --- | --- |
| Weeks with more ticket sales have fuller hotels (0.70) | exploratory | bootstrap of 156 weeks: 0.60 to 0.78 | season raises both |
| Weekend gap at the Honey Museum (0.30) | exploratory | most striking of 27 | to be tested on the 2026 survey |

> **No row goes without a limit:** a busy reader reads only this table.

#### [day4#check-exploring] How much is this finding worth?

*Checkpoint*

**Question:** An analyst compares churn between customers who did and did not use each of 40 app features. One feature shows a difference with p = 0.02. The team wants to announce "Feature X reduces churn". What should the analyst say?

- A. It is exploratory: expected among 40 looks; test it once on new customers
- B. It is confirmed, because the p-value is well below 0.05
- C. It will be confirmed once the test is rerun with more shuffles
- D. It should be discarded and left out of the report entirely

#### [day4#lab-4-3] Count the comparisons

Lab 4.3 · 25 min

Count the comparisons behind a headline pattern, simulate the most striking of 27 chance gaps, mark five past findings exploratory or confirmed and rewrite the finding.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D4_3_count_comparisons.ipynb)

- [ ] The headline gap and its p-value, taken alone (4 min)
- [ ] All 27 site-year gaps (5 min)
- [ ] The chance of at least one small p-value among 27 (2 min)
- [ ] Simulate the most striking of 27 gaps under no effect (6 min)
- [ ] Mark five past findings exploratory or confirmed (5 min)
- [ ] Rewrite the finding (3 min)
- [ ] ✱ Stretch: Count again with origin added to site and year

### Session 4: Segments without labels

#### [day4#s4] Segments without labels

*Session 4*

- Bring variables to one scale before k-means, and say why the raw columns fail
- Choose the number of segments from the elbow, the silhouette and stability across starts
- Profile and name segments by behaviour, and report them as exploratory

Course map: Day 4 of 4, session 4 of 4

#### [day4#who-is-coming] No column says what kind of visitor a holder is

*4,000 holders of the visitor pass*

- Six columns per holder: trips, nights, spend, weekend share, booking lead, sites.
- Segmentation, or clustering, looks for groups that behave alike, with no label to learn from.

- **k-means in four steps.** Place k centres. Give each unit to its nearest centre. Move each centre to the mean of its units. Repeat until nothing moves.

#### [day4#distance-is-units] On the raw columns, distance is riyals

*Raw columns*

| Column | Standard deviation | Share of the squared distance |
| --- | --- | --- |
| Spend per trip, SAR | 3,773 | 99.99% |
| Booking lead, days | 30 | 0.01% |
| Weekend share | 0.26 | 0.00% |

- Raw k-means cuts the long holidays in two by spend alone.

#### [day4#scale-first] Log the money, then put every column on one scale

*One scale for every column*

```python
# file: python
X["spend_per_trip_sar"] = np.log10(X["spend_per_trip_sar"])
Z = StandardScaler().fit_transform(X)   # (x - mean) / sd
labels = KMeans(n_clusters=4, n_init=10).fit(Z).labels_
```

- Standardising subtracts each column's mean and divides by its standard deviation (SD): each column now weighs the same.
- Four segments of 1,598, 1,201, 720 and 481 holders.

#### [day4#choose-k] Three readings choose the number of segments

*How many segments*

Figure: Two line charts against k from 2 to 8. The within-segment sum of squares falls steeply to k equals 4 and slowly after it. The mean silhouette is 0.56 at 2, 0.48 at 3, highest at 0.57 at 4, then falls to about 0.40 by 7 and 8

- The sum of squared distances to the segment centres always falls as k grows. Where the fall slows is the elbow: 2,791 from 3 to 4, then 707.
- The silhouette scores how well units sit in their segments, up to 1: highest at k = 4, 0.57.
- Use: four groups the board can act on.

#### [day4#stable-segments] Segments that are really there come back from another start

*Stability*

```text
# file: segment sizes, one random start per seed
k = 4   seeds 0, 1, 3, 4:  481  720  1,201  1,598
        seed 2:            719  760    840  1,681
k = 6   seed 0:            412  481  544  644  720  1,199
        seed 1:            200  481  520  686  914  1,199
```

- Keep the best of many starts, then rerun with other seeds.

#### [day4#profile-segments] A segment is named by what its members share

*Naming segments*

Figure: Heatmap of four segments by six columns, each cell the median of the standardised column on a diverging blue to orange scale: frequent day trips high on trips and low on nights, spend and lead; long holidays high on nights, spend, lead and sites; weekday business trips low on weekend share; weekend breaks high on weekend share

- Size first: 40%, 30%, 18%, 12%.
- Then medians in the original units: 12 trips and no nights; one trip of 9 nights booked 62 days ahead.

#### [day4#kmeans-always-answers] k-means returns k groups even where there are none

*A warning*

- **The stay register.** Silhouette 0.26 to 0.28 for every k from 2 to 6: no k stands out, and each k still gives k tidy segments.

- A segment is an exploratory finding: one year, one table.
- Check it on new data before services are planned around it.

#### [day4#check-segments] What comes first?

*Checkpoint*

**Question:** An analyst runs k-means on 12,000 members using age in years, yearly spend in riyals and visits per year. The segments differ mainly in spend. What should the analyst do first?

- A. Raise k until age and visits start to differ between the segments
- B. Log the spend, standardise all three columns, then segment again
- C. Keep the k with the highest silhouette, as the method intends
- D. Drop the spend column, since it dominates every segment

#### [day4#lab-4-4] Segments of the pass holders

Lab 4.4 · 25 min

Run k-means on 4,000 visitor-pass holders, see spend in riyals decide the raw segments, log and standardise the columns, choose k and profile four segments for the director.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D4_4_visitor_segments.ipynb)

- [ ] Profile the six columns and their scales (4 min)
- [ ] k-means on the columns as they are (4 min)
- [ ] Log the money, standardise, segment again (5 min)
- [ ] Choose k: elbow, silhouette and stability (6 min)
- [ ] Profile and name the segments for the director (6 min)
- [ ] ✱ Stretch: Run the same steps on the stay register, where no segments were planted, and read the silhouette

#### [day4#capstone-briefing] An exploratory report on a dataset you have not seen

*Capstone day*

- **A museums network.** One row per visit. For the head of programmes.
- **A municipal parks department.** One row per maintenance request. For the head of operations.
- **A group of driving schools.** One row per driving test. For the director of training.

- A public repository: a notebook that reruns from the raw data with a fixed seed, the rendered report, a README with the findings table.
- An 8-minute defence; one chart redrawn on request.

#### [day4#wrap-up] Four habits to take home

*Day 4, and the course*

- **Ask first.** A question with a unit and a comparison, written before the chart.
- **Set it against something.** A unit, a denominator, a baseline, a mix.
- **Draw it honestly.** Position for what matters, scales that fit the mark, uncertainty on the chart.
- **Say how you know.** Chance checked, comparisons counted, status and limit stated, and it reruns.

#### [day4#next] Your report, your defence

*Capstone*

Tonight: choose your dataset, read its dictionary and write a one-page plan with three to five questions.

- Do not open the data before the plan is written.
- Bring the repository with a first render that reruns, however short.
