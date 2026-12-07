"""Linear B documents (sign sequences per DAMOS item, with site) for calibration, read straight from the
DAMOS OSF zip (CC BY-NC-SA).  Reuses the tokenizer of linear-a-tested/src/build_linearb_words.py."""
import sys, os, json, zipfile, re
sys.path.insert(0, os.path.expanduser('~/undeciphered/src'))
from build_linearb_words import tokenize, clean_word
z = zipfile.ZipFile(os.path.expanduser('~/undeciphered/raw/damos_osf/DAMOS_raw.zip'))
docs = []
for n in z.namelist():
    if not n.endswith('.json') or 'item_' not in n: continue
    d = json.loads(z.read(n)); it = d.get('item', {})
    content = it.get('content') or ''
    words = []
    for tok in tokenize(content):
        r = clean_word(tok)
        if r is None: continue
        form, flags = r
        if flags & {'fragment', 'restored', 'erased'}: continue
        words.append(form.split('-'))
    if words:
        docs.append({'id': it.get('id'), 'site': it.get('ishort') or '?', 'heading': it.get('heading_short') or it.get('heading') or '', 'words': words})
json.dump(docs, open(os.path.expanduser('~/cyprominoan/data/lb_docs.json'), 'w'))
import collections
c = collections.Counter(d['site'] for d in docs)
print(len(docs), 'docs', c.most_common(6), sum(len(s) for d in docs for s in d['words']), 'sign tokens')
