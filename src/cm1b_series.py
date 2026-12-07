"""Per-series detail of the narrow-archive control: each large Linear B series (>= CM2's token count) as a
block vs the rest of Linear B, at CM1-vs-CM2 sizes; 10 draws each.  Places CM2's divergence among them."""
import sys, os, json, random, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cm1_unity import load, chunks, take, ztest, ROOT
rng = random.Random(7)
g, lbd, la_tab, la_non, la_all, lbser = load()
CH = {k: chunks(v) for k, v in g.items()}; sizes = {k: sum(map(len, v)) for k, v in CH.items()}
out = {}
for k, v in sorted(lbser.items(), key=lambda kv: -sum(map(len, kv[1]))):
    if sum(map(len, v)) < sizes['CM2']: continue
    other = [d for kk, vv in lbser.items() if kk != k for d in vv]
    zs = sorted(ztest(take(chunks(v), sizes['CM2'], rng), take(chunks(other), sizes['CM1'], rng), rng)[1] for _ in range(10))
    out[k] = {'z_median': zs[5], 'z_min': zs[0], 'z_max': zs[-1]}
    print(k, round(zs[0], 1), round(zs[5], 1), round(zs[-1], 1), flush=True)
r = json.load(open(os.path.join(ROOT, 'results', 'cm1_unity.json'))); r['series_detail_CM1_vs_CM2_sizes'] = out
json.dump(r, open(os.path.join(ROOT, 'results', 'cm1_unity.json'), 'w'), indent=1)
