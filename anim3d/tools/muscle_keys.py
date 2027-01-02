#!/usr/bin/env python3
"""muscle_keys.py [AN_DIR] — check every activate() key in ex_*.py against model.json part names.
Prints keys that hit nothing (no glow) and keys that hit both arm and leg parts (wrong glow)."""
import json, re, glob, sys, os
d = sys.argv[1] if len(sys.argv) > 1 else '.'
parts = json.load(open(os.path.join(d, 'model.json')))['parts']
keys = {}
for f in sorted(glob.glob(os.path.join(d, 'ex_*.py'))):
    if 'bak' in f: continue
    for m in re.finditer(r"activate\((.*)", open(f).read()):
        for k in re.findall(r"'([^']+)'", m.group(1)): keys.setdefault(k, os.path.basename(f))
leg = re.compile(r'hallucis|digitorum longus|digitorum brevis|tibialis|fibularis|peroneus|gastrocnemius|soleus|plantar|vastus|gluteus|popliteus|sartorius|gracilis')
arm = re.compile(r'carpi|pollicis|digiti minimi|indicis|brachii|brachialis|deltoid|triceps|superficialis|profundus|palmaris|pronator|supinator|anconeus|extensor digitorum (left|right)')
bad = 0
for k, f in sorted(keys.items()):
    if k in ('LR', 'slide'): continue
    hits = [p for p in parts if all(t in p for t in k.split('&'))]
    if not hits: print('NOHIT', k, f); bad += 1
    elif any(leg.search(p) for p in hits) and any(arm.search(p) for p in hits): print('ARM+LEG', k, f, hits[:6]); bad += 1
print('ok' if not bad else '%d suspicious keys' % bad)
