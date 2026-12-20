---
course: "Exploratory Analysis and Visualisation"
code: "DS-203"
version: "2027.7.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-203/slides/day3.html"
---

# Exploratory Analysis and Visualisation

## Day 3: Building honest charts

A chart as a specification: marks, encodings and scales chosen so that the picture and the numbers agree

#### [day3#title] Building honest charts

*SDAIA Academy · Exploratory Analysis and Visualisation*

Day 3: A chart as a specification: marks, encodings and scales chosen so that the picture and the numbers agree

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-203

#### [day3#agenda] Building honest charts

*Today*

- **Session 1 · Marks, encodings and scales**: A chart is data, marks, encodings and scales; choosing the channel for the comparison that matters
- **Session 2 · Small multiples**: Small multiples: when panels beat one crowded chart, and what shared and free scales each let a reader compare
- **Session 3 · Charts that mislead**: Six ways a correct number becomes a wrong impression, and the repair for each
- **Session 4 · Colour, labels and Arabic text**: Colour that survives colour-vision deficiency and print, labels that carry the finding, and charts that read in Arabic and English

#### [day3#review-day-2] What does the director need beside this number?

*Review · Day 2*

**Question:** A report says: "Branch C has the most late deliveries: 310 this quarter." Before the sentence is printed, what has to stand beside 310?

- A. The average number of late deliveries per branch
- B. The number of late deliveries in the quarter before
- C. A test of whether the gap between branches is chance
- D. The deliveries Branch C made, so 310 becomes a rate

### Session 1: Marks, encodings and scales

#### [day3#s1] Marks, encodings and scales

*Session 1*

- Describe any chart as data, marks, encodings and scales
- Rank position, length, area and colour by how precisely they are read
- Build a layered chart from a written specification

Course map: Day 3 of 4, session 1 of 4

#### [day3#chart-as-specification] Every chart is four decisions

*Describing any chart*

| Part | The decision | In lab 3.1 |
| --- | --- | --- |
| **Data** | what one row is | one site: complaints, visitors, rate |
| **Marks** | the shape drawn for each row | a circle, a rule, a text |
| **Encodings** | which column drives which visual channel: position, length, size, colour | rate → x, site → y, visitors → size |
| **Scales** | how values become positions, sizes and colours | x from zero; sites sorted by rate |

> **The grammar of graphics** describes every chart by these four parts. "Bar chart" names one common combination.

#### [day3#channels-ranked] Give the most precise channel to the comparison that matters

*Reading precision*

| Item | Value |
| --- | --- |
| Position on a common scale | most precise |
| Length |  |
| Angle and slope |  |
| Area |  |
| Colour intensity | least precise |

- A small difference shows in position long before it shows in area or shade.
- Colour hue tells groups apart; it does not order them.
- Sort bars by value, unless the groups have an order of their own.

#### [day3#specification-to-code] The written specification and the code have the same four parts

*The four parts in code*

```python
alt.Chart(rates).mark_circle().encode(                       # data, mark
    x=alt.X("per_thousand:Q",                                # encoding: a quantity
            scale=alt.Scale(zero=True),                      # scale: from zero
            title="Complaints per thousand visitors, 2023 to 2025"),
    y=alt.Y("site:N", sort="-x", title=None),                # a name, sorted by x
).properties(title="Complaints per thousand visitors by site")
```

- `:Q` a quantity, `:N` a name, `:O` an order, `:T` a time. The type picks the default scale.
- Sorting and titles are part of the specification, not decoration.

#### [day3#layers] Layers share the data and the scales, and add one mark each

*Adding marks*

Figure: Rule, circle and text: three layers.

- The rate has position; the visitors have area.
- The largest circle is fifth from the top.
- One chart now says what lab 2.2 needed a paragraph for.

```python
alt.layer(rule, dot, label)
```

#### [day3#change-one-mark] Change one part and you can say what was gained and lost

*Points or bars*

Figure: The same data, x and y, as bars.

- Bars are familiar and read fast.
- A bar's length already carries the rate, so size is taken: **the visitors drop off the chart**.
- A bar is measured from its base. A point is read by its place.

> **The rule that follows.** Bars and areas need an axis from zero. Points and lines may use an axis that starts elsewhere, if the chart says so.

#### [day3#check-grammar] Which channel for which variable?

*Checkpoint*

**Question:** A chart must let a manager compare average waiting time across 12 clinics, and also show roughly how many patients each clinic sees. Which specification serves that?

- A. Clinic on y, patients on x, waiting time as circle size
- B. Clinic on y sorted by wait, waiting time on x, patients as circle size
- C. Clinic on y, patients on x, waiting time as colour intensity
- D. A pie chart with one slice per clinic, sized by waiting time

#### [day3#lab-3-1] A chart from a written specification

Lab 3.1 · 25 min

Rebuild one chart from a written specification: complaint rates by site as marks, encodings, scales and a text layer.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D3_1_chart_from_spec.ipynb)

- [ ] Read the specification: data, marks, encodings (3 min)
- [ ] The base chart: position for the rate (6 min)
- [ ] Sort, start the scale at zero, write the titles (5 min)
- [ ] A second encoding and a text layer (6 min)
- [ ] Change one mark and say what the reader loses (3 min)
- [ ] Write the reading (2 min)
- [ ] ✱ Stretch: Write the specification of a chart from lab 1.3 in the same form

### Session 2: Small multiples

#### [day3#s2] Small multiples

*Session 2*

- Replace a crowded chart with small multiples
- Choose shared scales to compare levels and free scales to compare shapes
- State the scale choice on the chart

Course map: Day 3 of 4, session 2 of 4

#### [day3#crowded-chart] When does each market peak?

*Five markets on one panel*

Figure: Monthly arrivals by origin market.

- When does Europe peak? Does Asia have a season?
- Two lines share the bottom sixth of the chart; the legend is decoded for every line.
- One panel answers one question, which market is largest, and hides four.

#### [day3#shared-scales] Small multiples: the same chart, one panel per group

*One panel per group*

Figure: One y scale for all panels.

- No legend: each panel is labelled. Once one panel is understood, all are.
- A shared scale, one y scale for every panel, compares levels across panels: who is big.
- Asia and Europe are still flat lines.

#### [day3#free-scales] Give each panel its own scale, and the shapes appear

*A scale per panel*

Figure: Each panel has its own scale from zero.

- A free scale fits each panel to its own group, still from zero.
- Europe peaks in **December**, in every other market's low season.
- Asia has almost no season and the steepest growth.
- Heights can no longer be compared across panels, and the chart says so.

#### [day3#which-scale-for-which-question] The question chooses the scale

*Choosing the scale*

| The reader should compare | Scales | Because |
| --- | --- | --- |
| levels: which market is largest | shared | heights mean the same in every panel |
| shapes: who has a season, and when | free, from zero | each shape fills its panel |
| growth: who grew fastest | shared, on an index | every line starts at 100 |

> **What goes wrong.** Free scales with no note. The reader compares heights across panels anyway and concludes that all markets are the same size.

#### [day3#limits-of-small-multiples] Small multiples trade exact comparison for clarity

*When panels stop helping*

- **They suit.** Three to about twenty groups; one simple chart repeated; a reader who compares patterns.
- **They strain.** Two lines whose gap is the message: put those on one panel, where the gap has position.
- **They need.** A deliberate order of panels, identical axes in type, and few tick labels on each.

> **A useful middle way.** Draw every group in grey in every panel and highlight one. The reader gets the shape and the place among the others.

#### [day3#check-facets] Shared or free?

*Checkpoint*

**Question:** Weekly sales of 8 product lines are drawn as small multiples. The largest line sells fifty times the smallest. The manager asks: "Which lines have a December peak?" Which design answers that?

- A. A shared y scale, so that all eight panels can be compared
- B. A single panel with eight lines, one colour for each line
- C. A y scale per panel from zero, with a note that scales differ
- D. A y scale per panel, fitted tightly to each line's range

#### [day3#lab-3-2] Arrivals in small multiples

Lab 3.2 · 25 min

Facet arrivals by origin market, draw the panels with shared and with free scales and choose the one that answers each question.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D3_2_facet_arrivals.ipynb)

- [ ] Five lines in one panel: what can be read (4 min)
- [ ] One panel per market, shared scale (5 min)
- [ ] The same panels with free scales (5 min)
- [ ] What each version answers: peak month and peak-to-trough ratio (5 min)
- [ ] Choose, order the panels and say the scale on the chart (4 min)
- [ ] Write the reading (2 min)
- [ ] ✱ Stretch: Index each market to 2023 = 100 and compare with the free-scale version

### Session 3: Charts that mislead

#### [day3#s3] Charts that mislead

*Session 3*

- Name the fault of a misleading chart
- Repair a chart by changing its scale, window, measure or encoding
- Say what a reader concludes before and after the repair

Course map: Day 3 of 4, session 3 of 4

#### [day3#six-faults] Six charts, every number correct, every impression wrong

*The board's earlier report*

| Fault | What it does | Repair |
| --- | --- | --- |
| **Cut baseline** | a bar's axis does not start at zero | start at zero, or change the mark |
| **Picked window** | a few periods chosen out of many | show the whole series |
| **Count for rate** | counts compared across unequal groups | divide by the denominator |
| **Two axes** | two scales stretched until shapes agree | one variable against the other |
| **Running total** | a cumulative line, which can only rise | plot the amount per period |
| **Uneven steps** | unequal periods drawn as equal steps | equal periods on a time axis |

#### [day3#fault-cut-baseline] "Satisfaction collapsed in 2025"

*Fault 1 · Cut baseline*

Figure: As published: the axis runs from 4.0 to 4.2.

Figure: Repaired: bars from zero.

- A bar says "this much". Cut the base and the 2025 bar is half the 2024 bar for a fall of 2%.
- If 0.08 matters, use points on a stated axis, with the uncertainty shown (Day 4).

#### [day3#fault-picked-window] "Arrivals up 37% in a year"

*Fault 2 · Picked window*

Figure: As published: two months of thirty-six.

Figure: Repaired: every month.

- October 2024 was the first Honey Festival. The typical yearly growth is about 7%.
- Ask of any two-point comparison: why these two points?

#### [day3#fault-count-for-rate] "The Cable Car is our problem site"

*Fault 3 · Count for rate*

Figure: As published: complaints.

Figure: Repaired: per thousand visitors.

- The picture of yesterday's lab 2.2: the busiest site leads any count.
- The repair changes the **measure**, not the drawing.

#### [day3#fault-two-axes] "Hotels follow the sites exactly"

*Fault 4 · Two axes*

Figure: As published: two y axes, each fitted to its line.

Figure: Repaired: one variable against the other.

- A dual-axis chart gives each series its own y axis. With two free axes, any two series can be made to overlap.
- The scatter shows the relation at its true strength: 0.70, loosely.

#### [day3#fault-running-total] "Local visits keep climbing"

*Fault 5 · Running total*

Figure: As published: arrivals since January 2023.

Figure: Repaired: arrivals per month.

- A running total rises whenever anything arrives at all. It cannot show a fall.
- Local arrivals fell 6% over two years: 258,000 in 2023, 242,000 in 2025.

#### [day3#fault-uneven-steps] "Arrivals fell off a cliff in 2025"

*Fault 6 · Uneven steps*

Figure: As published: years, a half year and two months.

Figure: Repaired: three periods of equal length.

- A year, half a year and a month were drawn as equal steps.
- Yearly arrivals: 842,000, 914,000, 998,000.

#### [day3#decoration-and-3d] 3D and decoration distort the values they wrap

*Not one of the six, and just as common*

- A 3D bar is read against a back plane the eye cannot place: its height is ambiguous.
- In a tilted 3D pie, near slices look larger than far slices of the same value.
- Shadows, pictures and gradients add ink that encodes nothing.

- **Repair.** Flat marks on a plain background. Every mark encodes a variable, or it goes.

#### [day3#before-you-publish] Five questions before a chart goes out

*A checklist*

- Does a bar or an area start at zero?
- Is the whole period shown, in equal steps?
- Is it the right measure: rate, per period, per unit?
- Is there one y axis, and no 3D or decoration?
- Does the title say what the chart shows, and no more?

- **The test of a repair.** Write what a reader concludes from the chart before and after. If the two sentences agree, the fault was cosmetic. In all six cases here they disagree.

#### [day3#check-misleading] Name the fault

*Checkpoint*

**Question:** A slide shows app downloads "since launch" as a line that rises every month, under the title "Growth is accelerating". Monthly downloads have in fact been falling for half a year. Which fault is this, and which repair?

- A. Cut baseline: restart the y axis of the line at zero
- B. Picked window: add the months before the launch
- C. Two axes: move downloads to a second panel
- D. Running total: plot the downloads of each month

#### [day3#lab-3-3] Repair six misleading charts

Lab 3.3 · 25 min

Repair six misleading charts from the board's earlier report and name each fault: a cut baseline, a picked window, counts for rates, two axes, a running total and uneven time steps.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D3_3_repair_six_charts.ipynb)

- [ ] Name the fault of each of the six charts (5 min)
- [ ] Repair charts 1 to 3: baseline, window, rate (9 min)
- [ ] Repair charts 4 to 6: two axes, running total, time steps (9 min)
- [ ] Write what a reader now concludes (2 min)
- [ ] ✱ Stretch: Find a seventh chart in your own work and name its fault

### Session 4: Colour, labels and Arabic text

#### [day3#s4] Colour, labels and Arabic text

*Session 4*

- Choose a palette by the type of variable and test it for colour-vision deficiency
- Add a second channel so that colour is never the only carrier
- Produce one chart in Arabic and in English from the same code

Course map: Day 3 of 4, session 4 of 4

#### [day3#palette-by-variable] The type of the variable chooses the kind of palette

*Colour is an encoding*

- **Categorical.** Names with no order: origin market, site. Distinct hues of similar weight. Five to seven at most.
- **Sequential.** Low to high: a count, a rate. One hue from light to dark, as in the heatmap of lab 2.1.
- **Diverging.** Two directions from a midpoint: above and below a baseline. Two hues meeting in a neutral colour.

> **What goes wrong.** A rainbow for a quantity: the eye sees bands where the data has none. Or a light-to-dark ramp for names: the reader sees an order that does not exist.

#### [day3#diverging-scale] Centre a diverging scale on the value that means "as expected"

*A diverging scale at work*

Figure: Heatmap of 24 months, 2024 and 2025 in two rows and January to December in columns, each cell the percentage of arrivals above or below the seasonal baseline, coloured blue below zero, white at zero and orange above, each cell labelled: almost every cell is pale, between minus 5 and plus 4, and three cells are strong orange, October 2024 plus 29, February 2025 plus 18 and October 2025 plus 29

- Excess over the baseline of lab 2.3: orange above, blue below, white at zero.
- Equal ends, −30 to +30, so equal gaps look equal.

#### [day3#colour-vision] Can every reader tell these lines apart?

*Accessible colour*

Figure: The draft chart: five lines of yearly arrivals indexed to 100 in 2023, in red, green, orange, brown and blue, with axis titles year and index and the title Arrivals

- Some readers have a colour-vision deficiency: colours that differ for you look alike to them.
- Under red-green deficiency the draft's red and green are **7 units** apart: hard to tell.
- The first five Okabe-Ito colours keep every pair above **18**. Test it; do not trust your own screen.

#### [day3#second-channel] Colour is never the only carrier

*Redundant encoding*

Figure: Safe palette, and a dash pattern per market.

- A second channel repeats the first: dash for lines, shape for points.
- Better still, **label the lines directly** at their ends and drop the legend.
- The test: print the chart in grey. Can each line still be named?

#### [day3#labels-carry-the-finding] The title states the finding; the rest says how to read it

*The words on a chart*

| Text | Draft | Finished |
| --- | --- | --- |
| Title | Arrivals | Arrivals grew fastest from the smallest markets |
| Subtitle | none | Yearly arrivals by origin market, 2023 = 100 |
| y axis | index | Arrivals, 2023 = 100 |
| Legend | origin | Origin market |

- A title that names the finding can be checked against the chart. "Arrivals" cannot be wrong, or useful.
- Units, the base of an index, the period and the source belong on the chart, since charts get copied without their page.

#### [day3#one-function-two-languages] The words live in a file; the chart is drawn by one function

*Two languages*

```python
L = U.js("labels.json")                       # every text, in Arabic and English

def chart(data, lang):
    T = L["text"][lang]                       # title, subtitle, x, y, legend
    d = data.assign(origin_label=data["origin"].map(L["origins"]) if lang == "ar" else data["origin"])
    return alt.Chart(d).mark_line().encode(
        x=alt.X("year:O", title=T["x"]), y=alt.Y("index:Q", title=T["y"]),
        color=alt.Color("origin_label:N", title=T["legend"]),
    ).properties(title=alt.Title(T["title"], subtitle=T["subtitle"]))
```

- The data keeps its own column; the labels are mapped at drawing time.
- Two charts copied and edited by hand drift apart at the first correction.

#### [day3#arabic-details] In Arabic the words move; the data does not

*The Arabic chart*

Figure: The Arabic version, from the same function.

- Title anchored at the right; y axis on the right.
- House style of this course: Western digits, and time from left to right, in both versions.
- Let the text engine shape and order Arabic. **Never reverse or reshape strings by hand.**

#### [day3#check-colour] Which change comes first?

*Checkpoint*

**Question:** A line chart of four regions uses red, green, blue and orange lines and a legend. It will be printed in a bilingual annual report. Which single change helps the most readers?

- A. Label each line at its end, and give each its own dash pattern
- B. Make the four lines thicker so that the colours show better
- C. Use four shades of one blue, from light to dark
- D. Add the region names to the legend in both languages

#### [day3#lab-3-4] One chart, two languages, safe colours

Lab 3.4 · 25 min

Make one chart readable in Arabic and English and colour-blind safe: test the palette, add a second channel and draw both language versions from one function.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-203/blob/main/labs/D3_4_bilingual_chart.ipynb)

- [ ] Test the supplied palette for colour-vision deficiency (4 min)
- [ ] A safe palette and a second channel (6 min)
- [ ] One function, two languages: titles and names from a label file (7 min)
- [ ] Arabic details: axis side, alignment, digits (5 min)
- [ ] Write the reading (3 min)
- [ ] ✱ Stretch: Replace the legend with a label at the end of each line

#### [day3#wrap-up] A chart is decisions you can defend

*Day 3*

- **Four parts.** Data, marks, encodings, scales. Position goes to the comparison that matters.
- **Panels.** Shared scales for levels, free scales for shapes, and the choice written on the chart.
- **Six faults.** Baseline, window, measure, axes, running totals, steps. Test a repair by what a reader concludes.
- **The finish.** A tested palette, a second channel, a title that states the finding, one function for two languages.

#### [day3#next] Check and segment

*Day 4*

Could it be chance, how to draw what is not known, why the best of many comparisons looks real, and groups found in data without labels.

- Tonight, pick one finding of this week that you would announce, and ask: could it be chance?
- Tomorrow evening you choose your capstone dataset.
