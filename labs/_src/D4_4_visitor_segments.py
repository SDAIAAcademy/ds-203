# %% [markdown]
# # Lab 4.4 · Segments of the pass holders
#
# Day 4 · Session 4 (Segments without labels) · 25 min.
#
# The director's first question was "who is actually coming?". The board's visitor pass records what each of its 4,000 holders did in 2025: trips, nights, spend, weekends, how far ahead they booked and how many sites they saw. No column says what kind of visitor a holder is. You look for groups of holders who behave alike: first with k-means on the columns as they are, then on columns brought to one scale. You choose the number of segments, check that they do not move with the random start, and describe each segment so that the director can use it.
#
# **AI policy.** The tutor may hint at syntax in steps 1 to 4. Naming the segments and writing the two sentences are your own work, assistant off.
#
# **Reference state.** `U.pass_holders()`, 4,000 rows, one per pass holder; `pass_id` is a pseudonymised key. `U.kmeans(X, k, seed)` and `U.silhouette(X, labels)` wrap scikit-learn. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Profile the six columns and their scales (4 min)
# - [ ] 2 · k-means on the columns as they are (4 min)
# - [ ] 3 · Log the money, standardise, segment again (5 min)
# - [ ] 4 · Choose k: elbow, silhouette and stability (6 min)
# - [ ] 5 · Profile and name the segments for the director (6 min)
# - [ ] ✱ Stretch · k-means on the stay register, where no segments were planted

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-203.git"
    if not Path("/content/ds-203").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-203"], check=True)
    os.chdir("/content/ds-203/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("tourism.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
import tourism as U
alt = U.alt()
pd.set_option("display.width", 160)
print("mode:", U.MODE)

# %%
passes = U.pass_holders()
F = U.PASS_FEATURES
print(len(passes), "pass holders")
passes.head()

# %% [markdown]
# ## 1 · Six columns, six scales (4 min)
#
# k-means measures how far apart two holders are by adding up their differences on every column. Before running it, look at the units: trips, nights, riyals, a share between 0 and 1, days, sites.
#
# ✏️ **Exercise** · Write `spreads(p)`: the standard deviation of each of the six columns in `F`, sorted from largest to smallest, and the share of the total variance (the sum of the six variances) that each column holds.

# %%
def spreads(p):
    # BEGIN SOLUTION
    sd = p[F].std(ddof=0).sort_values(ascending=False)
    var = p[F].var(ddof=0)
    return pd.DataFrame({"sd": sd, "share_of_variance": (var / var.sum()).reindex(sd.index)})
    # END SOLUTION


# %%
try:
    SPREAD = spreads(passes)
except NotImplementedError:
    SPREAD = U.reference("d4_4", "spreads")
U.keep("d4_4", "spreads", SPREAD)
print(SPREAD.round(4))
U.check(SPREAD.index[0] == "spend_per_trip_sar" and SPREAD["share_of_variance"].iloc[0] > 0.99,
        "spend per trip, in riyals, holds more than 99% of the total variance")

# %% [markdown]
# **Look at.** A difference of 1 in the weekend share is the largest possible: a holder who comes only at weekends against one who never does. A difference of 1 riyal in spend is nothing. On the raw columns, distance is almost entirely a difference in riyals.

# %% [markdown]
# ## 2 · k-means on the columns as they are (4 min)
#
# ✏️ **Exercise** · Write `raw_segments(p, k)`: run `U.kmeans` with `seed=1` on the six columns as they are (`p[F].to_numpy(float)`) and return the segment of each holder (the model's `labels_`).

# %%
def raw_segments(p, k):
    # BEGIN SOLUTION
    return U.kmeans(p[F].to_numpy(float), k, seed=1).labels_
    # END SOLUTION


# %%
try:
    RAW = raw_segments(passes, 4)
except NotImplementedError:
    RAW = U.reference("d4_4", "raw")
U.keep("d4_4", "raw", RAW)
raw_profile = passes.assign(segment=RAW).groupby("segment")[F].median().assign(holders=pd.Series(RAW).value_counts().sort_index())
print(raw_profile.round(2))


def split_by_spend(prof):
    """Two segments that are the same kind of holder (trips, nights and lead time alike) and differ in spend."""
    for i in prof.index:
        for j in prof.index:
            a, b = prof.loc[i], prof.loc[j]
            if i < j and a["trips_2025"] == b["trips_2025"] and abs(a["nights_per_trip"] - b["nights_per_trip"]) < 1 and abs(a["lead_days"] - b["lead_days"]) < 10:
                return True
    return False


U.check(split_by_spend(raw_profile), "two raw segments are the same kind of holder, cut in two by spend alone")

# %% [markdown]
# **Look at.** Two segments have about 9 nights, one trip and two months of booking lead: one kind of holder, split by how much they spend. Another segment mixes holders who come at weekends with holders who never do. The algorithm did what it was asked: it minimised distances, and distance here means riyals.

# %% [markdown]
# ## 3 · Log the money, put every column on one scale (5 min)
#
# Spend multiplies (nights times party times a daily rate), so take its logarithm first, as on Day 1. Then **standardise** every column: subtract its mean and divide by its standard deviation. A difference of one standard deviation then counts the same on every column.
#
# ✏️ **Exercise** · Write `prepare(p)`: copy the six columns, replace spend with its base-10 logarithm, and return the standardised array (`StandardScaler().fit_transform`).

# %%
from sklearn.preprocessing import StandardScaler


def prepare(p):
    # BEGIN SOLUTION
    X = p[F].copy()
    X["spend_per_trip_sar"] = np.log10(X["spend_per_trip_sar"])
    return StandardScaler().fit_transform(X)
    # END SOLUTION


# %%
try:
    Z = prepare(passes)
except NotImplementedError:
    Z = U.reference("d4_4", "z")
U.keep("d4_4", "z", np.round(Z, 4))
U.check(np.allclose(Z.mean(axis=0), 0, atol=1e-3) and np.allclose(Z.std(axis=0), 1, atol=1e-3), "every column now has mean 0 and standard deviation 1")
SCALED = U.kmeans(Z, 4, seed=1).labels_
sizes = sorted(np.bincount(SCALED).tolist())
print("segment sizes, scaled:", sizes, " raw:", sorted(np.bincount(RAW).tolist()))
U.check(all(abs(a - b) <= 10 for a, b in zip(sizes, [481, 720, 1201, 1598])), "four segments of about 480, 720, 1,200 and 1,600 holders")

# %% [markdown]
# ## 4 · How many segments? (6 min)
#
# Three pieces of evidence, read together:
# - the **within-segment sum of squares** (`inertia_`): it always falls as k grows; look for the k after which it falls slowly (the elbow);
# - the **mean silhouette**: for each holder, how much closer it is to its own segment than to the next one, from -1 to 1; higher is better;
# - **stability**: run k-means from one random start with several seeds; segments that are really in the data come back the same.
#
# ✏️ **Exercise** · Write `k_table(X, ks)`: for each k in `ks`, run `U.kmeans(X, k, seed=1)` and return a table with columns `k`, `within` (the model's `inertia_`) and `silhouette` (`U.silhouette(X, labels)`).

# %%
def k_table(X, ks):
    # BEGIN SOLUTION
    rows = []
    for k in ks:
        m = U.kmeans(X, k, seed=1)
        rows.append({"k": k, "within": float(m.inertia_), "silhouette": U.silhouette(X, m.labels_)})
    return pd.DataFrame(rows)
    # END SOLUTION


# %%
try:
    KT = k_table(Z, range(2, 9))
except NotImplementedError:
    KT = U.reference("d4_4", "k_table")
U.keep("d4_4", "k_table", KT)
print(KT.round(3).to_string(index=False))
best = int(KT.loc[KT["silhouette"].idxmax(), "k"])
w = KT.set_index("k")["within"]
U.check(best == 4 and (w[3] - w[4]) > 2 * (w[4] - w[5]), "the silhouette is highest at k = 4, and the fall in the sum of squares slows after 4")

long_k = KT.melt(id_vars="k", value_vars=["within", "silhouette"], var_name="measure", value_name="value")
long_k["measure"] = long_k["measure"].map({"within": "Within-segment sum of squares", "silhouette": "Mean silhouette"})
c_k = alt.Chart(long_k).mark_line(point=True).encode(
    x=alt.X("k:O", title="Number of segments, k", axis=alt.Axis(labelAngle=0)),
    y=alt.Y("value:Q", title=None, scale=alt.Scale(zero=True)),
).properties(width=300, height=220).facet(
    column=alt.Column("measure:N", title=None, sort=["Within-segment sum of squares", "Mean silhouette"])
).resolve_scale(y="independent").properties(title=alt.Title("Four segments: the elbow and the best silhouette agree", subtitle="k-means on the six standardised columns, 4,000 pass holders"))
U.show(c_k, "d4_4_choose_k")

# %% [markdown]
# Stability: one random start per run (`starts=1`), five seeds, for k = 4 and k = 6. Compare the segment sizes.

# %%
STAB = {k: [sorted(np.bincount(U.kmeans(Z, k, seed=s, starts=1).labels_).tolist()) for s in range(5)] for k in (4, 6)}
for k, runs in STAB.items():
    print(f"k = {k}:")
    for s, r in enumerate(runs):
        print(f"  seed {s}: {r}")
same4 = max(sum(r == x for x in STAB[4]) for r in STAB[4])
same6 = max(sum(r == x for x in STAB[6]) for r in STAB[6])
U.keep("d4_4", "stability", {"k4_same": same4, "k6_same": same6})
U.check(same4 >= 3 and same6 < same4, "k = 4 comes back the same from most starts; k = 6 changes with the seed")

# %% [markdown]
# **Look at.** One seed at k = 4 may land in a worse solution: k-means can stop in a local optimum. That is why `U.kmeans` keeps the best of 10 starts by default. At k = 6 the sizes change from seed to seed: the extra segments are cuts through a group, not groups.

# %% [markdown]
# ## 5 · Describe each segment (6 min)
#
# A segment is what its members have in common. The profile gives its size and the median of each column, read against the median of all holders.
#
# ✏️ **Exercise** · Write `profile(p, labels)`: one row per segment with `holders`, `share` (of all holders), the median of each column in `F`, and `top_origin` with `top_origin_share` (the most common origin market and its share in the segment). Then write `name_segment(row)`, which reads one row of the profile and returns a short name that describes behaviour, for example "frequent day trips".

# %%
def profile(p, labels):
    # BEGIN SOLUTION
    d = p.assign(segment=labels)
    g = d.groupby("segment")
    out = g[F].median()
    out.insert(0, "share", g.size() / len(d))
    out.insert(0, "holders", g.size())
    top = g["origin"].agg(lambda s: s.value_counts().index[0])
    out["top_origin"] = top
    out["top_origin_share"] = g["origin"].agg(lambda s: s.value_counts(normalize=True).iloc[0])
    return out.sort_values("holders", ascending=False)
    # END SOLUTION


def name_segment(row):
    # BEGIN SOLUTION
    if row["nights_per_trip"] < 0.5:
        return "frequent day trips"
    if row["nights_per_trip"] >= 5:
        return "long holidays"
    if row["weekend_share"] < 0.4:
        return "weekday business trips"
    return "weekend breaks"
    # END SOLUTION


# %%
try:
    PROF = profile(passes, SCALED)
    PROF["name"] = PROF.apply(name_segment, axis=1)
except NotImplementedError:
    PROF = U.reference("d4_4", "profile")
U.keep("d4_4", "profile", PROF)
print(PROF.round(2).to_string())
U.check(PROF["name"].nunique() == 4 and abs(PROF["share"].sum() - 1) < 1e-9, "four segments, four different names, shares that add to 1")

z = pd.DataFrame(Z, columns=F).assign(segment=SCALED).groupby("segment")[F].median()
z.index = PROF.loc[z.index, "name"]
heat = z.reset_index().melt(id_vars="name", var_name="column", value_name="z")
c_p = alt.Chart(heat).mark_rect().encode(
    x=alt.X("column:N", title=None, sort=F, axis=alt.Axis(labelAngle=-30)),
    y=alt.Y("name:N", title=None, sort=list(PROF["name"])),
    color=alt.Color("z:Q", title="Median, in SD from the mean", scale=alt.Scale(scheme="blueorange", domain=[-2, 2], domainMid=0)),
) + alt.Chart(heat).mark_text(fontSize=12).encode(x=alt.X("column:N", sort=F), y=alt.Y("name:N", sort=list(PROF["name"])), text=alt.Text("z:Q", format="+.1f"))
c_p = c_p.properties(width=460, height=200, title=alt.Title("Each segment is high on some columns and low on others",
                                                             subtitle="Median of each standardised column; orange above all holders, blue below"))
U.show(c_p, "d4_4_profiles")

# %% [markdown]
# ✏️ **Exercise** · Two sentences for the director: the segments, with their sizes and what sets each apart, and what this result does not yet show. Assistant off.

# %%
def reading():
    # BEGIN SOLUTION
    return ("Pass holders fall into four segments: frequent day trips from this region (1,598 holders, 40%, about 12 trips and no nights), weekend breaks (1,201, 2 nights, booked about 12 days ahead), long holidays (720, one trip of about 9 nights, booked two months ahead) and weekday business trips (481, few weekend days). "
            "The segments were found by exploring one year of pass data, so they describe behaviour, not people or causes, and should be checked on the 2026 pass data before services are planned around them.")
    # END SOLUTION


# %%
try:
    READING = reading()
except NotImplementedError:
    READING = U.reference("d4_4", "reading")
U.keep("d4_4", "reading", READING)
U.say("For the director", READING)
U.reading_check(READING, [["four", "4 segments"], ["day"], ["holiday", "long"], ["explor", "check", "test"]], "the reading")

# %% [markdown]
# ## ✱ Stretch · Where nothing was planted
#
# Run the same steps on the stay register (`U.stays()`): nights, the logarithm of spend, the logarithm of one plus the booking lead, and party size, standardised, on a sample of stays. Compute the silhouette for k from 2 to 6. What does k-means return when the data holds no clear groups?

# %%
def stretch():
    # BEGIN SOLUTION
    s = U.stays().dropna(subset=["spend_sar", "nights"])
    X = np.column_stack([s["nights"], np.log10(s["spend_sar"]), np.log10(1 + s["booking_lead_days"]), s["party_size"]])
    X = StandardScaler().fit_transform(X)
    X = X[U.rng(44).choice(len(X), size=U.pick(3000, 1500), replace=False)]
    out = {k: round(U.silhouette(X, U.kmeans(X, k, seed=1).labels_), 3) for k in range(2, 7)}
    print("silhouette by k on the stay register:", out)
    print("k-means returned k groups every time; none of them stands out")
    return out
    # END SOLUTION


try:
    U.keep("d4_4", "stays_silhouette", stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why did the raw segments split the long holidays in two?
#    <details><summary>Answer</summary>Distance added the columns in their own units, and spend in riyals held more than 99% of the variance. The split followed spend alone.</details>
# 2. The silhouette is 0.57 at k = 4 and 0.56 at k = 2. Why choose 4?
#    <details><summary>Answer</summary>The elbow, the silhouette and stability agree on 4, and four segments with different trips, nights and weekends are something the board can act on. Two segments merge holders who behave differently.</details>
# 3. Are the four segments a finding?
#    <details><summary>Answer</summary>An exploratory one: they describe one year of one table. Check that they come back on new data before planning services around them.</details>
#
# ## Carry forward
#
# This is the last lab. The capstone datasets are in `capstone/data`; choose one tonight and write three to five questions before you open it.
