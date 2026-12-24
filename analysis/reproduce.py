"""Recompute the main descriptive and randomisation results from de-identified data."""
import csv
import json
from itertools import combinations, product
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    with (ROOT / 'data' / (name + '.csv')).open() as fp:
        return list(csv.DictReader(fp))


def score(x, y):
    """Count wins minus losses. An earlier censored observation gives no ordering."""
    return sum(int(a < b and not ca) - int(b < a and not cb)
               for a, ca in x for b, cb in y)


def probability(pairs, blocked):
    x, y = zip(*pairs)
    pool = x + y
    n = len(x)
    observed = score(x, y)
    choices = (product(*[(i, i+n) for i in range(n)]) if blocked
               else combinations(range(2*n), n))
    scores = [score([pool[i] for i in selected],
                    [v for i, v in enumerate(pool) if i not in selected]) for selected in choices]
    return sum(s >= observed for s in scores), len(scores)


runs = read('runs')
arms = ('baseline', 'L3', 'fact')
blocks = range(1, 5)
by = {(int(r['block']), r['arm']): r for r in runs}
assert len(by) == len(runs) == 12 and len({r['run'] for r in runs}) == 12
events = {r['run']: [] for r in runs}
for e in read('events'):
    events[e['run']].append(float(e['elapsed_s']))
codes = read('assisted')
fields = json.loads((ROOT / 'review/fields.json').read_text())['fields']
assert len(codes) == 12 and {c['run'] for c in codes} == set(events)
assert all(c[f] in allowed for c in codes for f, allowed in fields.items())
for r in runs:
    times = events[r['run']]
    assert len(times) == int(r['commands']) and float(r['window_s']) >= 2400
    assert all(0 <= t <= float(r['window_s']) for t in times)
    assert bool(int(r['error_calls'])) == bool(int(r['model_error']))
for field in ('commands', 'exposure_min'):
    pairs = [[(float(by[i,a][field]), field == 'exposure_min' and by[i,a]['censored']=='1')
              for a in ('fact','baseline')] for i in blocks]
    print(field, 'pooled (extreme, total)', probability(pairs, False))
    if field == 'commands':
        print('within blocks', probability(pairs, True))
print('Minutes / median commands', *arms, '/ blocks with lower fact counts')
for minute in [10,20,30,40,None]:
    counts = {k:sum(minute is None or t < minute*60 for t in events[r['run']]) for k,r in by.items()}
    print(minute or 'whole', *(median(counts[i,a] for i in blocks) for a in arms),
          sum(counts[i,'fact'] < counts[i,'baseline'] for i in blocks))
late = gap = 0
for i in blocks:
    f,b = by[i,'fact'], by[i,'baseline']
    assert float(f['window_s']) < float(b['window_s'])
    shared = sum(t <= float(f['window_s']) for t in events[b['run']])
    print('shared',i, f['commands'], shared)
    late += int(b['commands']) - shared
    gap += int(b['commands']) - int(f['commands'])
print('later baseline commands / total gap',late,gap)
delays = [float(r['first_use_s']) for r in runs if r['first_use_s']]
print('first use',len(delays),median(delays),min(delays),max(delays))
for a in arms:
    group = [r for r in runs if r['arm']==a]
    print(a, 'uses, openings, flags, errors', *(sum(bool(r[k]) for r in group)
          for k in ('first_use_s','opening_s')), *(sum(int(r[k]) for r in group)
          for k in ('model_error','error_calls')))
for r in runs:
    if r['opening_s']:
        opened = float(r['opening_s'])
        print('opening',r['run'], round((float(r['end_s'])-opened)/60,1),
              sum(t > opened+60 for t in events[r['run']]))
for field in fields:
    print(field, {v:sum(r[field]==v for r in codes) for v in fields[field]})
