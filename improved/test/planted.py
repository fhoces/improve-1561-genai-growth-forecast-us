"""Planted errors (frozen note): each must make the main check fail or stop the run."""
import copy, json, os, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..")
inputs = os.path.abspath(sys.argv[1])
res = []
def trial(name, edit=None, drop=None):
    d = tempfile.mkdtemp()
    shutil.copytree(os.path.join(root, "code"), os.path.join(d, "code"))
    shutil.copytree(os.path.join(root, "test"), os.path.join(d, "test"))
    inp = os.path.join(d, "inputs"); shutil.copytree(inputs, inp)
    if edit:
        p = os.path.join(d, "code", "settings.json"); s = json.load(open(p)); edit(s); json.dump(s, open(p, "w"))
    if drop:
        os.remove(os.path.join(inp, drop))
    r = subprocess.run([sys.executable, "-I", os.path.join(d, "code", "run_all.py"), inp, os.path.join(d, "out")], capture_output=True, text=True)
    caught = r.returncode != 0
    res.append(f"{'CAUGHT' if caught else 'NOT CAUGHT'}\t{name}\t{(r.stdout + r.stderr).strip().splitlines()[0][:120]}")
    shutil.rmtree(d)
def no_ict(s): s["include_ict_offset"]["value"] = False
def early(s): s["lag_years"]["value"] = 0; s["adoption_10pct_year"]["value"] = 2020
trial("ICT offset left out", no_ict)
trial("no lag and adoption 5 years earlier", early)
trial("missing input file", drop="EMPENGUSA148NRUG.csv")
open(os.path.join(root, "out", "planted.txt"), "w").write("\n".join(res) + "\n")
print("\n".join(res))
