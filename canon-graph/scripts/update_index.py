"""Correct skill-index.json from the skill files and the graph: exact start_line, end_line and
line_count for each Area, plus the cross-Part Areas and Parts its text cites. Nothing else changes."""
import collections, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = f'{ROOT}/.claude/canon-manifest/skill-index.json'
raw = open(P, 'rb').read().decode('utf-8')
idx = json.loads(raw)


def dump(d):
    out = json.dumps(d, indent=1, ensure_ascii='\\u' in raw)
    if '\r\n' in raw:
        out = out.replace('\n', '\r\n')
    return out + raw[len(raw.rstrip()):]


# refuse to reformat: a round trip of the untouched file must be byte-identical
first_run = 'start_line' not in idx[0]['areas'][0]
assert not first_run or dump(idx) == raw, 'round trip would reformat skill-index.json'

g = json.load(open(f'{ROOT}/canon-graph/graph.json', encoding='utf-8'))
spans, fixed = {}, 0
for s in idx:
    lines = open(f"{ROOT}/{s['output_path']}", encoding='utf-8').read().rstrip('\n').split('\n')
    heads, fence = [], False  # a '#' line inside a ``` block is not a heading (as in canon_linker.py)
    for i, l in enumerate(lines, 1):
        if l.strip().startswith('```'):
            fence = not fence
        elif not fence and (m := re.match(r'(#{1,6})\s+(.*)', l)):
            heads.append((i, len(m[1]), m[2]))
    for a in s['areas']:
        start = next(i for i, lv, h in heads if lv == 2 and re.match(rf"Area {a['area']}\b", h))
        end = next((i - 1 for i, lv, _ in heads if i > start and lv <= 2), len(lines))
        fixed += a['line_count'] != end - start + 1
        a['line_count'], a['start_line'], a['end_line'] = end - start + 1, start, end
        spans[(s['output_path'], s['part'], a['area'])] = (start, end)

part_of = {s['output_path']: s['part'] for s in idx}
by_file = collections.defaultdict(list)
for (path, part, area), (a, b) in spans.items():
    by_file[path].append((a, b, part, area))
line_of = {n['id']: n for n in g['nodes'] if n['id'].startswith('s_')}
cites = collections.defaultdict(collections.Counter)
for l in g['links']:
    if l['relation'] not in ('cites_part', 'cites_area', 'cites_rule') or l['confidence'] != 'EXTRACTED':
        continue
    n = line_of.get(l['source'])
    if not n or n['source_file'] not in by_file:
        continue
    ln = int(n['source_location'][1:])
    t = l['target'].split('_')
    if t[0] == 'part':
        tp, ta = int(t[1]), int(t[3]) if len(t) > 3 else None
    else:
        tp, ta = int(t[1]), None
    for a, b, part, area in by_file[n['source_file']]:
        if a <= ln <= b and tp != part:
            cites[(part, area)][(tp, ta)] += 1
for s in idx:
    for a in s['areas']:
        c = cites.get((s['part'], a['area']), {})
        a['cites'] = [{'part': p, **({'area': x} if x is not None else {}), 'count': n}
                      for (p, x), n in sorted(c.items(), key=lambda kv: (kv[0][0], kv[0][1] or 0))]
open(P, 'wb').write(dump(idx).encode('utf-8'))
print('areas', len(spans), 'line_count corrected', fixed, 'areas with cites', len(cites))
