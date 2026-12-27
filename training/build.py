"""Builds train.jsonl and test.jsonl from the checked pairs (pares_*.tsv).

Each line of a pares file is: Spanish sentence<TAB>LSE gloss. Lines starting with # are comments.
Every pair has passed check.js (DILSE signs, grammar rules, agreement with the app's rules engine).
About 10% of the pairs go to the test set, chosen by a fixed hash so the split never changes.
"""
import glob, hashlib, json, os

here = os.path.dirname(os.path.abspath(__file__))
pairs, seen = [], set()
gen, votes = set(), set()
for path in sorted(glob.glob(os.path.join(here, 'pares_*.tsv'))):
    is_gen = os.path.basename(path).startswith(('pares_gen', 'pares_ds', 'pares_votos'))
    is_vote = os.path.basename(path).startswith(('pares_11', 'pares_12'))
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#') or '\t' not in line:
            continue
        es, lse = (s.strip() for s in line.split('\t', 1))
        key = es.lower().rstrip('.')
        if key in seen:
            continue
        seen.add(key)
        pairs.append((es, lse))
        if is_gen:
            gen.add(es)
        if is_vote:
            votes.add(es)

def is_test(es):
    return es not in votes and int(hashlib.sha1(es.encode('utf-8')).hexdigest(), 16) % 10 == 0

def row(es, lse):
    return json.dumps({'messages': [{'role': 'user', 'content': es}, {'role': 'assistant', 'content': lse}]}, ensure_ascii=False)

# Generated pairs (pares_gen*.tsv, from generar.py) and the AI-made dataset (pares_ds.tsv) only train; the hand-written ones count twice so the
# 3,500 template sentences don't drown them. Cal's voted sentences (pares_11, pares_12) always train. The test set is only hand-written pairs.
train = [row(*p) for p in pairs if p[0] in gen] + [row(*p) for p in pairs if p[0] not in gen and not is_test(p[0])] * 2
test = [row(*p) for p in pairs if p[0] not in gen and is_test(p[0])]
open(os.path.join(here, 'train.jsonl'), 'w', encoding='utf-8').write('\n'.join(train) + '\n')
open(os.path.join(here, 'test.jsonl'), 'w', encoding='utf-8').write('\n'.join(test) + '\n')
print(f'{len(pairs)} pares: {len(train)} para entrenar, {len(test)} para la prueba')
