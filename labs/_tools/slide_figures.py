"""Numbers and figures of three slides that no lab draws (course version 2027.3.0).

- Day 1, session 4, slide iqr-flags: the 1.5 x IQR rule on spend per party, on the riyal scale and on a log scale.
- Day 2, session 1, slide correlation-is-straight: a parallel example, not a lab. Daily visitors at the Cloud
  Lookout against midday temperature in 2025: a strong curved relation with a correlation near zero. The
  temperatures and visits are synthetic and seeded; they are not part of the case tables.
- Day 3, session 4, slide diverging-scale: the excess of each month over the seasonal baseline of lab 2.3,
  drawn on a diverging scale centred on zero.

    uv run python _tools/slide_figures.py                       # print the numbers the slides quote
    uv run python _tools/slide_figures.py --figs ../assets/figs # also write the SVG files
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tourism as U  # noqa: E402

SEED = 2033


def iqr_rule() -> dict:
    spend = U.stays()["spend_sar"].dropna()
    q1, q3 = spend.quantile([0.25, 0.75])
    iqr = q3 - q1
    hi, lo = q3 + 1.5 * iqr, q1 - 1.5 * iqr
    above = int((spend > hi).sum())
    ls = np.log10(spend)
    l1, l3 = ls.quantile([0.25, 0.75])
    li = l3 - l1
    lhi, llo = l3 + 1.5 * li, l1 - 1.5 * li
    out = {"n": len(spend), "q1": q1, "q3": q3, "iqr": iqr, "upper_fence": hi, "lower_fence": lo, "above": above,
           "above_share": above / len(spend), "log_upper_fence_sar": 10 ** lhi, "log_lower_fence_sar": 10 ** llo,
           "log_above": int((ls > lhi).sum()), "log_below": int((ls < llo).sum())}
    stays = U.stays().dropna(subset=["spend_sar", "nights"])
    flagged = stays[stays["spend_sar"] > hi]
    out["flagged_median_nights"] = float(flagged["nights"].median())
    out["all_median_nights"] = float(stays["nights"].median())
    return out


def lookout_days() -> pd.DataFrame:
    """365 days of 2025: midday temperature and visitors at the Cloud Lookout. Most visits on mild days."""
    rng = np.random.default_rng(SEED)
    days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    doy = days.day_of_year.to_numpy()
    temp = 23 + 11 * np.sin((doy - 110) / 365 * 2 * np.pi) + rng.normal(0, 3, len(days))
    visits = np.clip(520 - 2.6 * (temp - 23) ** 2 + rng.normal(0, 45, len(days)), 20, None)
    return pd.DataFrame({"date": days, "temp_c": np.round(temp, 1), "visitors": np.round(visits).astype(int)})


def correlation_numbers(d: pd.DataFrame) -> dict:
    r = float(np.corrcoef(d["temp_c"], d["visitors"])[0, 1])
    band = pd.cut(d["temp_c"], bins=[-np.inf, 15, 20, 26, 31, np.inf], labels=["below 15", "15 to 20", "20 to 26", "26 to 31", "above 31"])
    med = d.groupby(band, observed=True)["visitors"].median()
    return {"r": r, "days": len(d), "median_by_band": {str(k): float(v) for k, v in med.items()},
            "temp_min": float(d["temp_c"].min()), "temp_max": float(d["temp_c"].max())}


def excess_table() -> pd.DataFrame:
    m = U.monthly_total()
    m["month"] = pd.to_datetime(m["month"])
    m["year"], m["moy"] = m["month"].dt.year, m["month"].dt.month
    m = m.sort_values("month")
    yoy = (m["arrivals"] / m["arrivals"].shift(12) - 1).dropna()
    growth = float(yoy.median())
    y2023 = m[m["year"] == 2023].set_index("moy")["arrivals"]
    m["baseline"] = m["moy"].map(y2023) * (1 + growth) ** (m["year"] - 2023)
    m["excess_pct"] = 100 * (m["arrivals"] / m["baseline"] - 1)
    m.attrs["growth"] = growth
    return m[m["year"] > 2023]


def figures(out: str, d: pd.DataFrame, ex: pd.DataFrame) -> None:
    alt = U.alt()
    U.FIGS = out
    pts = alt.Chart(d).mark_circle(size=22, opacity=0.5).encode(
        x=alt.X("temp_c:Q", title="Midday temperature, °C", scale=alt.Scale(zero=False)),
        y=alt.Y("visitors:Q", title="Visitors that day", scale=alt.Scale(zero=True)))
    band = d.assign(t=(d["temp_c"] // 2) * 2 + 1).groupby("t", as_index=False)["visitors"].median()
    line = alt.Chart(band).mark_line(color=U.OKABE_ITO[1], strokeWidth=3).encode(x="t:Q", y="visitors:Q")
    c1 = (pts + line).properties(width=520, height=300,
                                 title=alt.Title("Correlation about zero, and a strong relation",
                                                 subtitle="Cloud Lookout, 365 days of 2025; line: median visitors in 2-degree bands. Synthetic data."))
    U.show(c1, "d2_1_curve")
    ex = ex.assign(mon=ex["month"].dt.strftime("%b"), yr=ex["year"].astype(str), label=ex["excess_pct"].round().astype(int).astype(str))
    order = list(pd.date_range("2025-01-01", periods=12, freq="MS").strftime("%b"))
    base = alt.Chart(ex).encode(x=alt.X("mon:O", sort=order, title=None), y=alt.Y("yr:O", title=None))
    rect = base.mark_rect().encode(color=alt.Color("excess_pct:Q", title="% above baseline",
                                                   scale=alt.Scale(scheme="blueorange", domain=[-30, 30], domainMid=0)))
    text = base.mark_text(fontSize=13).encode(text="label:N")
    c2 = (rect + text).properties(width=620, height=110,
                                  title=alt.Title("Three months stand far above the seasonal baseline",
                                                  subtitle="Arrivals against the 2023 season grown by the typical yearly growth, % above (orange) or below (blue)"))
    U.show(c2, "d3_4_diverging")


def main() -> None:
    q = iqr_rule()
    print("IQR rule on spend per party:")
    print(f"  n {q['n']:,}; Q1 {q['q1']:,.0f}; Q3 {q['q3']:,.0f}; IQR {q['iqr']:,.0f}; upper fence {q['upper_fence']:,.0f}; lower fence {q['lower_fence']:,.0f}")
    print(f"  above the upper fence: {q['above']:,} parties ({q['above_share']:.1%}); their median nights {q['flagged_median_nights']:.0f} against {q['all_median_nights']:.0f} for all")
    print(f"  on a log scale: fences {q['log_lower_fence_sar']:,.0f} and {q['log_upper_fence_sar']:,.0f} riyals; {q['log_below']} below, {q['log_above']} above")
    d = lookout_days()
    c = correlation_numbers(d)
    print(f"Cloud Lookout: r = {c['r']:+.2f} over {c['days']} days; temperatures {c['temp_min']:.0f} to {c['temp_max']:.0f}")
    print("  median visitors by temperature band:", {k: round(v) for k, v in c["median_by_band"].items()})
    ex = excess_table()
    print(f"seasonal baseline: typical yearly growth {ex.attrs['growth']:+.1%}")
    print("  excess by month:", {f"{r.month:%Y-%m}": round(r.excess_pct) for r in ex.itertuples()})
    if "--figs" in sys.argv:
        figures(sys.argv[sys.argv.index("--figs") + 1], d, ex)
        print("figures written")


if __name__ == "__main__":
    main()
