import json, sys, csv, re, collections
d = json.load(open(sys.argv[1]))
rows = list(csv.reader(open(sys.argv[2])))
seq = [re.sub(r'^1/CM(ADD)?_','',c).split('.')[:3] for _,c,_ in rows if c.endswith('.png')]
keys = ['.'.join([a,b,re.sub(r'[A-Za-z]$','',n)]) for a,b,n in seq]
runs = [k for i,k in enumerate(keys) if i==0 or keys[i-1]!=k]
print('runs', len(runs), 'distinct', len(set(runs)))
for r in d:
    if r['id'] in ('RASH.Atab.004','ENKO.Abou.017','KITI.Ipla.001','ENKO.Arou.001'):
        print(r['id'], r['site'], r['object'], r['subgroup'], len(r['signs']), ' '.join(r['signs'][:40]))
print(collections.Counter(r['object'] for r in d).most_common())
lens = sorted(r['n_syllabograms'] for r in d); print('median syll/inscr', lens[len(lens)//2], 'max', lens[-1], 'with<=3', sum(x<=3 for x in lens))
