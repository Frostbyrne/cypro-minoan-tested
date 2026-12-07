import csv, re, sys, collections
p = sys.argv[1]
pat = re.compile(r'^(?:(\d+)/)?CM_(.+)\.(r\d+[a-z]?|[A-Za-z]+\d*)\.(\d+)_(.+)\.png$')
labs = collections.Counter(); pref = collections.Counter(); bad = []; insc = set(); sites=collections.Counter(); objs=collections.Counter()
rows = list(csv.reader(open(p)))
print('ncols', collections.Counter(len(r) for r in rows))
names=set()
for r in rows:
    for c in r:
        if c.endswith('.png'): names.add(c)
for n in names:
    m = pat.match(n)
    if not m: bad.append(n); continue
    pref[m.group(1)] += 1; labs[m.group(5)] += 1; insc.add(m.group(2))
print('names', len(names), 'bad', len(bad), bad[:10])
print('prefix', pref)
print('labels', len(labs), sorted(labs.items(), key=lambda x:-x[1])[:15], [l for l in labs if not l.isdigit()])
print('inscriptions', len(insc))
for i in insc:
    parts=i.split('.'); sites[parts[0]]+=1; objs[re.sub(r'\d.*','',parts[1]) if len(parts)>1 else '?']+=1
print(sites); print(objs)
print(sorted(insc)[:40])
print(collections.Counter(re.match(pat, n).group(3)[:1] for n in names if pat.match(n)))
print(sorted({pat.match(n).group(3) for n in names if pat.match(n)})[:60])
