"""The changed-files AI pass. `plan` lists the sections that changed since the last pass as chunk
files for extraction agents; `done` records them as read. `init` records the whole repo as read.
Usage: python -X utf8 canon-graph/scripts/ai_delta.py plan|done|init"""
import glob, hashlib, json, os, re, sys

from graph_scope import is_project_archive

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace('\\', '/')
AI = f'{ROOT}/canon-graph/ai-extract'
STATE, PLAN, CAP = f'{AI}/state.json', f'{AI}/delta/plan.json', 140_000
SKIP_DIRS = {'.git', '__pycache__', 'node_modules', 'canon-manifest', 'canon-graph', 'graphify-out', 'session-log', 'agent-memory'}


def covered():
    for r, dirs, fs in os.walk(ROOT):
        relative = os.path.relpath(r, ROOT)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not is_project_archive(os.path.join(relative, d)))
        for f in sorted(fs):
            if os.path.splitext(f)[1].lower() in ('.md', '.toml', '.html', '.txt') and f != 'names.json':
                yield os.path.relpath(os.path.join(r, f), ROOT).replace('\\', '/')


def lines_of(p):
    return open(f'{ROOT}/{p}', encoding='utf-8-sig', errors='replace').read().split('\n')


def key(line):
    return hashlib.sha1(line.strip().encode('utf-8')).hexdigest()[:10]


def hashes(p):
    return sorted({key(l) for l in lines_of(p) if l.strip()})


def save(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(data, open(path, 'w', encoding='utf-8', newline='\n'), sort_keys=True, separators=(',', ':'))


mode = sys.argv[1] if len(sys.argv) > 1 else ''
if mode == 'init':
    save(STATE, {p: hashes(p) for p in covered()})
    print('state recorded')
elif mode == 'plan':
    state = json.load(open(STATE, encoding='utf-8'))
    segments = []
    for p in covered():
        L = lines_of(p)
        old = set(state.get(p, []))
        new = {i for i, l in enumerate(L) if l.strip() and key(l) not in old}
        if not new:
            continue
        starts = [0] + [i for i, l in enumerate(L) if re.match(r'#{1,3}\s', l) and i]
        for a, b in zip(starts, starts[1:] + [len(L)]):
            if any(a <= i < b for i in new):
                segments.append((p, a + 1, b, sum(len(x.encode()) + 1 for x in L[a:b])))
    used = [int(m[1]) for f in glob.glob(f'{AI}/delta/*.*') if (m := re.search(r'(\d+)\.(?:json|tsv)$', f))]
    n, chunks, cur = max(used, default=0), [], 0
    for s in segments:
        if not chunks or cur + s[3] > CAP or len(chunks[-1]) >= 25:
            chunks.append([])
            cur = 0
        chunks[-1].append(s)
        cur += s[3]
    ids = []
    os.makedirs(f'{AI}/delta', exist_ok=True)
    for c in chunks:
        n += 1
        ids.append(f'{n:04}')
        open(f'{AI}/delta/{n:04}.tsv', 'w', encoding='utf-8', newline='\n').write(''.join(f'{p}\t{a}\t{b}\n' for p, a, b, _ in c))
    save(PLAN, {'chunks': ids, 'files': sorted({s[0] for s in segments})})
    print(f"changed files: {len({s[0] for s in segments})}, chunks: {' '.join(ids) or 'none'}, about {sum(s[3] for s in segments) // 4000}k input tokens")
elif mode == 'done':
    state = json.load(open(STATE, encoding='utf-8'))
    plan = json.load(open(PLAN, encoding='utf-8'))
    missing = [c for c in plan['chunks'] if not os.path.exists(f'{AI}/delta/{c}.json')]
    if missing:
        sys.exit(f'not recorded: chunks without a result: {missing}')
    planned_files = [p for p in plan['files'] if not is_project_archive(p)]
    for p in planned_files:
        state[p] = hashes(p)
    save(STATE, state)
    os.remove(PLAN)
    print('recorded', len(planned_files), 'files')
else:
    sys.exit(__doc__)
