"""The US chain of the October 2023 report, from its printed parameters to the change in GDP growth."""
import csv, json, math, os, sys


def read_fred(path):
    if not os.path.exists(path):
        sys.exit(f"STOP: input missing: {os.path.basename(path)}")
    out = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            k = [c for c in row if c != "observation_date"][0]
            if row[k] not in ("", "."):
                out[int(row["observation_date"][:4])] = float(row[k])
    return out


def lp_growth(inputs, y0, y1):
    gdp = read_fred(os.path.join(inputs, "RGDPNAUSA666NRUG.csv"))
    emp = read_fred(os.path.join(inputs, "EMPENGUSA148NRUG.csv"))
    hrs = read_fred(os.path.join(inputs, "AVHWPEUSA065NRUG.csv"))
    x = {y: gdp[y] / (emp[y] * hrs[y]) for y in (y0, y1)}
    return 100 * math.log(x[y1] / x[y0]) / (y1 - y0)


def cdf(t, s):
    """Cumulative adoption as a share of the terminal rate."""
    p = s["year_point_offset"]["value"]
    t10 = s["adoption_10pct_year"]["value"] + p
    span = s["adoption_10_to_90_years"]["value"]
    mu = t10 + span / 2
    if s["shape"]["value"] == "normal":
        z90 = 1.2815515655446004  # standard normal 90th percentile
        sd = span / (2 * z90)
        return 0.5 * (1 + math.erf((t - mu) / (sd * math.sqrt(2))))
    if s["shape"]["value"] == "logistic":
        sc = span / (2 * math.log(9))
        return 1 / (1 + math.exp(-(t - mu) / sc))
    sys.exit("STOP: unknown shape")


def realized(t, s):
    """Share of the level gain realized by time t: adoption spread evenly over the lag."""
    lag = s["lag_years"]["value"]
    if lag <= 0:
        return cdf(t, s)
    h = s["grid_step"]["value"]
    n = max(1, int(round(lag / h)))
    return sum(cdf(t - (i + 0.5) * lag / n, s) for i in range(n)) / n


def run(inputs, s):
    y0, y1 = s["lp_period"]["value"]
    g = lp_growth(inputs, y0, y1)
    ict = s["ict_share_of_lp_growth"]["value"] * g
    L = s["ai_boost_pp_per_year"]["value"] * s["level_years"]["value"]
    off = ict * s["adoption_10_to_90_years"]["value"] if s["include_ict_offset"]["value"] else 0.0
    N = L - off
    a, b = s["horizon"]["value"]
    rows = []
    for t in range(a, b + 1):
        boost = N * (realized(t + 0.5, s) - realized(t - 0.5, s))
        slow = s["slowing_pp_at_end"]["value"] * (t - a) / (b - a)
        rows.append({"year": t, "ai_boost_pp": boost, "slowing_pp": slow, "change_pp": boost - slow})
    p = s["year_point_offset"]["value"]
    marg = {t: cdf(t + p + 0.5, s) - cdf(t + p - 0.5, s) for t in range(2020, 2051)}
    inter = {"lp_growth_2000_2019_pct": g, "ict_contribution_pp": ict, "level_boost_pct": L,
             "ict_offset_pct": off, "net_level_boost_pct": N,
             "adoption_median_year": next(t / 100 for t in range(202000, 205000) if cdf(t / 100, s) >= 0.5),
             "marginal_peak_share_of_terminal": max(marg.values()),
             "marginal_peak_year": max(marg, key=marg.get)}
    return rows, inter
