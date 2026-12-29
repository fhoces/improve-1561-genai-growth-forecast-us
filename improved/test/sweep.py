"""Diagnostic only, never decides: the US change in 2034 over the ranges the paper prints."""
import copy, itertools, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "code"))
import model
base = json.load(open(os.path.join(here, "..", "code", "settings.json")))
out = sys.argv[2]
lines = ["shape\tlag\tslowing\tchange_2034"]
for shape, lag, slow in itertools.product(["normal", "logistic"], [5, 7.5, 10], [0.10, 0.15, 0.20]):
    s = copy.deepcopy(base)
    s["shape"]["value"], s["lag_years"]["value"], s["slowing_pp_at_end"]["value"] = shape, lag, slow
    rows, _ = model.run(sys.argv[1], s)
    lines.append(f"{shape}\t{lag}\t{slow}\t{rows[-1]['change_pp']:.3f}")
open(os.path.join(out, "sweep-diagnostic.tsv"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
