"""One command: python3 code/run_all.py <inputs folder> [out folder]. Runs the US chain and then the checks."""
import csv, json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import model

if len(sys.argv) < 2:
    sys.exit("usage: python3 code/run_all.py <inputs folder> [out folder]")
inputs = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(here, "..", "out")
os.makedirs(out, exist_ok=True)
s = json.load(open(os.path.join(here, "settings.json")))
rows, inter = model.run(inputs, s)
with open(os.path.join(out, "us_change.tsv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
    w.writeheader()
    for r in rows:
        w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
json.dump({k: (round(v, 4) if isinstance(v, float) else v) for k, v in inter.items()},
          open(os.path.join(out, "intermediate.json"), "w"), indent=1)
with open(os.path.join(out, "choices.tsv"), "w") as f:
    f.write("setting\tvalue\twhere in the paper\n")
    for k, v in s.items():
        f.write(f"{k}\t{v['value']}\t{v['where']}\n")
r = subprocess.run([sys.executable, os.path.join(here, "..", "test", "check.py"), out])
sys.exit(r.returncode)
