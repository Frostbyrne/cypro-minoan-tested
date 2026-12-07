"""Build data/cm_corpus.json from sign2vec_d data/contexts/context.csv (Corazza et al. 2022).
Usage: python3 -I build_cm_corpus.py <context.csv> <out.json>
Center column of consecutive trigram rows gives the reading order. png names encode
CM[ADD]_<SITE>.<MaterialObject>.<NNN[face]>.<line>.<pos>_<label>.png
"""
import csv, json, re, sys, collections
src, out = sys.argv[1], sys.argv[2]
NAME = re.compile(r'^(?:\d+/)?(CM|CMADD)_(.+?)\.([AMPI][a-zé]+)\.(\d+[A-Za-z]?)\.(r\d*[a-z]*)\.(\d+)([a-z]*)_(.+)\.png$')
SITES = {'ENKO':'Enkomi','RASH':'Ras Shamra (Ugarit)','RS-1963':'Ras Shamra (Ugarit), RS 1963 find [inferred]',
 'KALA':'Kalavasos','KITI':'Kition','CYPR':'Cyprus, unknown findspot','CYPR(QM)':'Cyprus, unknown findspot (QM) [QM expansion unverified]',
 'ENKO(QM)':'Enkomi (QM) [QM expansion unverified]','MARO':'Maroni','KOUR':'Kourion','MYRT':'Myrtou-Pigadhes','HALA':'Hala Sultan Tekke',
 'PYLA':'Pyla-Kokkinokremos','MAAP':'Maa-Palaeokastro','TIRY':'Tiryns','KATY':'Katydhata','IDAL':'Idalion','PPAP':'Palaepaphos',
 'PARA':'Paramali [unverified]','ARPE':'Arpera','SYRI':'Syria, unknown findspot','PSIL':'Psilatos','ATHI':'Athienou','SALA':'Salamis',
 'KLAV':'Klavdia','ALAS':'Alassa','SANI':'Sanida','ERIMI-KAFKALLA-T2-2':'Erimi-Kafkalla','HISHULEY-CARMEL':'Hishuley Carmel (Israel)'}
MAT = {'A':'clay','M':'metal','P':'stone','I':'ivory'}
OBJ = {'eti':'label', 'bou':'ball','vas':'vessel','tab':'tablet','sce':'seal','rou':'cylinder','lin':'ingot','ins':'object (ins) [expansion unverified]',
 'bij':'jewellery','ost':'ostracon','pla':'plaque','blo':'block','éti':'label','pes':'loom weight','exv':'ex-voto','sta':'statuette'}
NUMERAL = re.compile(r'^[IXCVL]+$')
def tok(label):
    unc = label.endswith('_')
    l = label.rstrip('_')
    if l == 'I': return '|', unc
    if l == 'boh': return '?', False
    if l.isdigit(): return 'CM%03d' % int(l), unc
    if l == '012bis': return 'CM012bis', unc
    if NUMERAL.match(l): return 'NUM:' + l, unc
    return 'MARK:' + l, unc   # et, punto, P, SPACE (meaning per editors; see SOURCES.md)
import unicodedata
rows = [[unicodedata.normalize('NFC', x) for x in r] for r in csv.reader(open(src, newline='', encoding='utf-8'))]
recs = collections.OrderedDict(); order_seen = []
def rec(key, m):
    if key not in recs:
        site, mo, num = m.group(2), m.group(3), m.group(4)
        sub = 'CM2' if (site == 'ENKO' and mo == 'Atab') else ('CM3' if site in ('RASH','SYRI','RS-1963') else 'CM1')
        recs[key] = {'id': key, 'series': 'Olivier 2007 (##002-217)' if m.group(1)=='CM' else 'Ferrara 2012-13 additions (##ADD)',
            'site_code': site, 'site': SITES.get(site, site), 'object_code': mo,
            'object': MAT.get(mo[0], '?') + ' ' + OBJ.get(mo[1:], mo[1:]), 'subgroup': sub,
            'subgroup_basis': 'derived: CM2=ENKO Atab; CM3=RASH/SYRI/RS-1963; CM1=rest (reproduces Corazza et al. 2022 counts)',
            'tokens': [], 'n_edge_markers_dropped': 0}
    return recs[key]
def key_of(name):
    m = NAME.match(name)
    if not m: raise SystemExit('unparsed: ' + name)
    return '%s.%s.%s' % (m.group(2), m.group(3), re.sub(r'[A-Za-z]$', '', m.group(4))), m
last_pos = {}; NI = [0]; NG = [0]
for i, (l, c, r) in enumerate(rows):
    if c.endswith('.png'):
        k, m = key_of(c); R = rec(k, m)
        face = re.sub(r'^\d+', '', m.group(4)); line = face + ':' + m.group(5) + m.group(7); pos = int(m.group(6))
        prev = last_pos.get((k, line), 0)
        if pos != prev + 1:  # damaged signs removed by editors -> lacuna
            R['tokens'].append(('?', line, False, 'gap')); NG[0] += 1
        last_pos[(k, line)] = pos
        t, unc = tok(m.group(8)); R['tokens'].append((t, line, unc, c))
    elif c == 'None':
        # artificial divider at an unknown sequence edge (Corazza et al. 2022). Interior ones -> '?';
        # ones at a document boundary are dropped (counted in n_edge_markers_dropped).
        nb = [x for x in (l, r) if x.endswith('.png')]
        if not nb: continue
        k, m = key_of(nb[0]); R = rec(k, m)
        if len(nb) == 2 and key_of(nb[1])[0] == k and R['tokens']:
            R['tokens'].append(('?', R['tokens'][-1][1], False, 'edge')); NI[0] += 1
        else:
            R['n_edge_markers_dropped'] = R.get('n_edge_markers_dropped', 0) + 1
print('interior None ->?', NI[0], 'position gaps ->?', NG[0])
outl = []
for R in recs.values():
    toks = []
    for t in R.pop('tokens'):
        if t[0] == '?' and toks and toks[-1][0] == '?': continue  # collapse lacuna runs
        toks.append(t)
    lines = []
    for t in toks:
        if not lines or lines[-1]['line'] != t[1]: lines.append({'line': t[1], 'signs': []})
        lines[-1]['signs'].append(t[0])
    R['signs'] = [t[0] for t in toks]
    R['uncertain_idx'] = [i for i, t in enumerate(toks) if t[2]]
    R['lines'] = lines
    R['n_syllabograms'] = sum(s.startswith('CM') for s in R['signs'])
    outl.append(R)
json.dump(outl, open(out, 'w'), ensure_ascii=False, indent=0)
c = collections.Counter(); s = collections.Counter(); types = collections.Counter()
for R in outl:
    c[R['subgroup']] += 1
    for x in R['signs']:
        s[R['subgroup']] += x != '?' and not x.startswith('MARK:SPACE')
        if x.startswith('CM'): types[x] += 1
print('inscriptions', len(outl), dict(c)); print('non-lacuna tokens by subgroup', dict(s))
print('syllabogram tokens', sum(types.values()), 'types', len(types))
print('dividers', sum(R['signs'].count('|') for R in outl), 'lacunae', sum(R['signs'].count('?') for R in outl))
