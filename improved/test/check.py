"""Checks against the printed values of the report. Targets live here, never in code/."""
import csv, json, os, sys
out = sys.argv[1]
rows = {int(r["year"]): r for r in csv.DictReader(open(os.path.join(out, "us_change.tsv")), delimiter="\t")}
inter = json.load(open(os.path.join(out, "intermediate.json")))
c2034 = float(rows[2034]["change_pp"])
c2027 = float(rows[2027]["change_pp"])
checks = [
    ("MAIN US change in 2034 rounds to 0.4 (appendix, Change row; p.15)", f"{c2034:.4f} vs 0.4", 0.35 <= c2034 < 0.45),
    ("US change in 2027 at most 0.1 after rounding (p.16)", f"{c2027:.4f} vs <=0.1", round(c2027, 1) <= 0.1),
    ("adoption median in 2031-32 (p.13)", f"{inter['adoption_median_year']} vs 2031.0-2033.0", 2031.0 <= inter["adoption_median_year"] <= 2033.0),
    ("marginal adoption peak near 8% of firms, in the 2030s (Exhibit 13, drawn; x0.95 terminal)",
     f"{0.95*inter['marginal_peak_share_of_terminal']*100:.2f}% in {inter['marginal_peak_year']} vs about 8%",
     7.0 <= 0.95 * inter["marginal_peak_share_of_terminal"] * 100 <= 9.0 and 2030 <= inter["marginal_peak_year"] <= 2039),
]
with open(os.path.join(out, "checks.txt"), "w") as f:
    for name, pair, ok in checks:
        f.write(f"{'PASSED' if ok else 'FAILED'}\t{name}\t{pair}\n")
print(open(os.path.join(out, "checks.txt")).read())
sys.exit(0 if checks[0][2] else 1)
