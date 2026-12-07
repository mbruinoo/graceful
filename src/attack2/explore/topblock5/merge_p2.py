"""Merge p2_<m>_<e>*.json (phase2.py, roundrobin.py), direct_<m>.json and lowretry_<m>.json into bases5.json / results5.json
(run once for m = 5; the intermediate json files were deleted after the merge).
usage: python3 merge_p2.py m"""
import sys, os, json, glob
import tb5
m = int(sys.argv[1])
RES = os.path.join(tb5.HERE, 'results5.json')
R = json.load(open(RES)); B = tb5.BASES
for f in sorted(glob.glob(os.path.join(tb5.HERE, f"p2_{m}_*.json"))):
    e = int(os.path.basename(f)[:-5].split('_')[2])
    for T, d in json.load(open(f)).items():
        legs = d.pop('legs'); key = f"{m}:{e}:{T}"
        old = R.get(key)
        if old and old['status'] == 'found' and d['status'] != 'found': continue   # never downgrade
        if old and old['status'] != d['status']:
            d['earlier'] = old.get('earlier', []) + [{a: old.get(a) for a in ('status', 'sec', 'limit', 'workers')}]
        R[key] = d
        if d['status'] == 'found':
            legs = [tuple(x) for x in legs]
            assert tb5.check(m, legs) and tb5.replay(m, legs) and tb5.is_split(legs, int(T))
            B.setdefault(f"{m}:{e}", {})[T] = legs
fd = os.path.join(tb5.HERE, f"direct_{m}.json")
if os.path.exists(fd):
    for k, d in json.load(open(fd)).items():
        legs = d.pop('legs'); R[f"{m}:direct:{k}"] = d
        if d['status'] == 'found':
            legs = [tuple(x) for x in legs]; assert len(legs) == int(k) and tb5.check(m, legs) and tb5.replay(m, legs)
            B.setdefault(f"{m}:direct", {})[k] = legs
fl = os.path.join(tb5.HERE, f"lowretry_{m}.json")
if os.path.exists(fl):
    for key, d in json.load(open(fl)).items():
        d.pop('legs'); first = R.get(f"{m}:{key}")
        if first and ('first_attempt' in first or first.get('workers') == d['workers'] and first.get('limit') == d['limit']): continue
        if first: d['first_attempt'] = {a: first[a] for a in ('status', 'sec', 'limit', 'workers')}
        R[f"{m}:{key}"] = d
json.dump(B, open(tb5.BASEFILE, 'w')); json.dump(R, open(RES, 'w'), indent=0)
print("merged", {k: len(v) for k, v in B.items() if k.startswith(f"{m}:")})
