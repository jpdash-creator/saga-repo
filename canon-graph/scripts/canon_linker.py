"""Deterministic canon linker: every sentence, table row, code line and CSV row id of the repo
becomes a graph node with exact links, merged with the graphify AI chunks. Reads the repo, writes
only canon-graph/. Usage: python -X utf8 canon_linker.py [--skip-ai]"""
import csv, json, os, re, sys, glob, collections, hashlib

from graph_scope import is_character_kit_table, is_project_archive

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace('\\', '/')
OUT = f'{ROOT}/canon-graph'
WORK = f'{OUT}/ai-extract'
SKIP_DIRS = {'.git', '__pycache__', 'node_modules', 'canon-graph', 'graphify-out', '.graphify-venv'}
SKIP_EXT = {'.png', '.svg', '.jpg', '.jpeg', '.gif', '.pyc', '.docx', '.stackdump'}
csv.field_size_limit(10**7)

nodes, links, seen_links = {}, [], set()


def node(i, label, ftype='concept', src='', loc=None):
    if i not in nodes:
        nodes[i] = {'id': i, 'label': label, 'file_type': ftype, 'source_file': src, 'source_location': loc}
    return i


def link(a, b, rel, src='', conf='EXTRACTED', score=1.0):
    if a == b or (a, b, rel) in seen_links:
        return
    seen_links.add((a, b, rel))
    links.append({'source': a, 'target': b, 'relation': rel, 'confidence': conf,
                  'confidence_score': score, 'source_file': src, 'weight': 1.0})


def slug(s):
    return re.sub(r'[^\w]+', '_', s.casefold()).strip('_')


def read(p):
    return open(f'{ROOT}/{p}', encoding='utf-8-sig', errors='replace').read()


files = []
for r, dirs, fs in os.walk(ROOT):
    relative = os.path.relpath(r, ROOT)
    dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not is_project_archive(os.path.join(relative, d)))
    for f in sorted(fs):
        if os.path.splitext(f)[1].lower() not in SKIP_EXT:
            files.append(os.path.relpath(os.path.join(r, f), ROOT).replace('\\', '/'))
csv_files = [f for f in files if f.lower().endswith('.csv')]
text_files = [f for f in files if not f.lower().endswith('.csv')]
file_id = {p: node('file_' + slug(p), p, 'code' if p.endswith('.py') else 'document', p) for p in files}

# ---------- Parts, Areas, checks, commands, agents, skills ----------
index = json.loads(read('.claude/canon-manifest/skill-index.json'))
skill_part, skill_of_file = {}, {}
for s in index:
    part = s['part']
    skill_of_file[s['output_path']] = part
    skill_part[s['skill_id']] = part
    if part is None:
        continue
    pid = node(f'part_{part}', f"Part {part} {s['title']}", 'concept', s['output_path'])
    if s['output_path'] in file_id:
        link(pid, file_id[s['output_path']], 'defined_in')
    for a in s['areas']:
        aid = node(f"part_{part}_area_{a['area']}", f"Part {part} Area {a['area']} {a['title']}", 'concept', s['output_path'])
        link(pid, aid, 'contains', s['output_path'])
for p in text_files:
    m = re.match(r'\.claude/commands/(.+)\.md$', p)
    if m:
        link(node(f'command_{slug(m[1])}', '/' + m[1], 'concept', p), file_id[p], 'defined_in')
    m = re.match(r'\.claude/agents/(.+)\.md$', p)
    if m:
        link(node(f'agent_{slug(m[1])}', m[1], 'concept', p), file_id[p], 'defined_in')
for n in range(1, 25):
    node(f'check_{n}', f'Gate 1 Check #{n}')

# ---------- CSV rows, keyed by the first-column id ----------
ID_RE = re.compile(r'[A-Z]{2,6}(?:-[A-Z0-9]{2,6}){1,5}')
rows, csv_ids = [], {}
for p in csv_files:
    data = list(csv.reader(read(p).splitlines()))
    if not data or not data[0] or not data[0][0].strip().lower().endswith('_id'):
        continue  # no id column (the file node still exists)
    is_kit = is_character_kit_table(data[0])
    for ln, row in enumerate(data[1:], start=2):
        if not row or not row[0].strip():
            continue
        key = row[0].strip()
        if is_kit:
            i = node(f'row_kit_{slug(p)}_{ln}', key, 'document', p, f'L{ln}')
        else:
            i = node(f'row_{slug(key)}', key, 'document', p, f'L{ln}')
            csv_ids.setdefault(key, i)
        link(file_id[p], i, 'contains', p)
        rows.append((p, i, row if is_kit else row[1:]))
for p, i, cells in rows:  # a cell that names another row's first-column id
    for c in cells:
        for tok in re.split(r'[;|,\s]+', c.strip()):
            if tok in csv_ids:
                link(i, csv_ids[tok], 'references_id', p)

# ---------- story names, from the ledgers ----------
names = {}  # tuple of words -> entity id
WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*")


def add_name(raw, home, src):
    n = re.sub(r'[*_`]', '', raw)
    n = re.sub(r'\s*\(.*?\)\s*', ' ', n).strip(' .:')
    w = tuple(WORD.findall(n))
    if not w or len(w) > 7 or not w[0][0].isupper() or len(n) < 3:
        return
    if len(w) == 1 and w[0].lower() in {'name', 'entity', 'status', 'none', 'open', 'total', 'type', 'kind', 'file'}:
        return
    e = node(f'entity_{slug(n)}', n, 'concept', src)
    names.setdefault(w, e)
    if home:
        link(e, home, 'recorded_in', src)


for p in text_files:
    m = re.match(r'\.claude/story-memory/(ledger-[^/]+)/(.+)\.md$', p)
    if not m or '_rename-map' in p:
        continue
    text = read(p)
    if m[2] != '_index' and not m[2].startswith('_'):
        h = re.search(r'^# (.+)$', text, re.M)
        if h:
            add_name(re.split(r'\s+[—–]\s+', h[1])[0].title() if h[1].isupper() else re.split(r'\s+[—–:]\s+', h[1])[0], file_id[p], p)
        add_name(m[2].replace('-', ' ').title(), file_id[p], p)
    else:
        col = None
        for line in text.splitlines():
            if not line.startswith('|'):
                col = None
                continue
            cells = [c.strip() for c in line.strip('|').split('|')]
            if col is None:
                col = 0 if cells and re.search(r'(?i)\bname\b', cells[0]) else -1
                continue
            if col == 0 and cells and not set(cells[0]) <= {'-', ':', ' '}:
                add_name(cells[0], file_id[p], p)
max_words = max((len(k) for k in names), default=1)

# ---------- text units ----------
rule_defs = {}  # (part or file, number) -> node
RULE_DEF = re.compile(r'^(?:(?:#{2,6}\s+|[-*]\s+|\|\s*)?\*\*Rule\s+((?:\d+\.){1,5}\d+[a-z]?)|(?:#{2,6}\s+|[-*]\s+)?(?:\*\*)?(?:Rule\s+)?((?:\d+\.){1,5}\d+[a-z]?)\s*(?:[:—–]|\.\s))')
AREA_HEAD = re.compile(r'^##\s+Area\s+(\d+)\b')
SENT = re.compile(r'(?<=[.!?])["\'*\)]*\s+(?=[\*"\'(\[`]?[A-Z0-9])')
units = []  # (file, line, node, text)
area_span = {}
for p in text_files:
    if p.startswith('.claude/canon-manifest/') or p.endswith('names.json'):
        continue  # structured data: linked through their entries above, not by sentence
    fid, part = file_id[p], skill_of_file.get(p)
    stack = [(0, fid)]
    md = p.endswith('.md')
    fence = False
    cur_area = None
    lines = read(p).split('\n')
    for ln, raw in enumerate(lines, start=1):
        line = raw.strip()
        if line.startswith('```'):
            fence = not fence
        if not line or set(line) <= set('-|:=*_ `#'):
            continue
        h = None if fence or not md else re.match(r'^(#{1,6})\s+(.*)', line)
        if h:
            lvl = len(h[1])
            while stack[-1][0] >= lvl:
                stack.pop()
            sid = node(f'sec_{slug(p)}_{ln}', h[2][:200], 'document', p, f'L{ln}')
            link(stack[-1][1], sid, 'contains', p)
            stack.append((lvl, sid))
            am = AREA_HEAD.match(line)
            if lvl <= 2:
                cur_area = int(am[1]) if am else None
                if cur_area is not None and part is not None:
                    link(node(f'part_{part}_area_{cur_area}', f'Part {part} Area {cur_area}'), sid, 'defined_in', p)
        parts_ = [line] if (h or fence or line.startswith('|') or not md) else SENT.split(line)
        for k, s in enumerate(x for x in parts_ if x and x.strip()):
            uid = node(f's_{slug(p)}_{ln}_{k}', s.strip()[:400], 'code' if p.endswith('.py') else 'document', p, f'L{ln}')
            link(stack[-1][1], uid, 'contains', p)
            units.append((p, ln, uid, s.strip()))
            d = RULE_DEF.match(s.strip()) if k == 0 else None
            if d and part is not None:
                num = d[1] or d[2]
                r = node(f'rule_{part}_{slug(num)}', f'Part {part} Rule {num}', 'rationale', p, f'L{ln}')
                rule_defs.setdefault((part, num), r)
                link(r, uid, 'defined_in', p)
                link(f'part_{part}', r, 'contains', p)
            if part is not None:  # a rule declared inside a bold lead-in, e.g. **Canonical Rule (Rule 33.4.1 - ...)
                for num in re.findall(r'\*\*[^*]{0,60}?\(?Rule\s+((?:\d+\.){1,5}\d+)\s*[\u2014\u2013]', s):
                    r = node(f'rule_{part}_{slug(num)}', f'Part {part} Rule {num}', 'rationale', p, f'L{ln}')
                    rule_defs.setdefault((part, num), r)
                    link(r, uid, 'defined_in', p)

# ---------- explicit references ----------
PART_RULE = re.compile(r'Part\s+(\d+)\s+(?:Rules?|§)\s+((?:\d+\.){1,5}\d+[a-z]?)')
RULE = re.compile(r'\bRules?\s+((?:\d+\.){1,5}\d+[a-z]?)')
PART_AREA = re.compile(r'Part\s+(\d+),?\s+(?:§\s*)?Areas?\s+(\d+)')
SKILL_AREA = re.compile(r'`?([a-z]+(?:-[a-z]+)+-law)`?\s+§\s*Area\s+(\d+)')
PART = re.compile(r'\bParts?\s+(\d{1,2})\b(?!\.\d)')
AREA = re.compile(r'\bAreas?\s+(\d{1,2})\b(?!\.\d)')
CHECK = re.compile(r'\bChecks?\s+#?(\d{1,2})\b|#(\d{1,2})\b')
COMMAND = re.compile(r'(?<![\w/.])/([a-z]+(?:-[a-z]+)+|status|find|pause|threads|timeline)\b')
CODES = [('law', re.compile(r'\b(P\d{1,2}-(?:L)?\d{1,2}|CDL2?-L\d+)\b')),
         ('threshold', re.compile(r'\bThreshold\s+([A-Z]{1,3}-\d+)\b')),
         ('layer', re.compile(r'\bLayer\s+(L\d{1,2})\b|\b(L(?:0[1-9]|[12]\d|3[0-6]))\b')),
         ('element', re.compile(r'\belements?\s+(\d{1,2}-(?:\d{1,2}|[A-Z]))\b')),
         ('chapter_ref', re.compile(r'\b(\d\.\d\.\d\.\d{3}(?:\.\d\d)?)\b')),
         ('amendment', re.compile(r'(?:Canon Amendment|Author ruling,?)\s+(\d{4}-\d\d-\d\d)'))]
PATHISH = re.compile(r'(?:\.?[\w\-]+/)*[\w\-]+\.(?:md|py|json|csv|toml|html|txt)\b')
by_name = collections.defaultdict(list)
for p in files:
    by_name[p.rsplit('/', 1)[-1]].append(p)
agents = [n for n in nodes if n.startswith('agent_')]
skills = {s['skill_id']: s['output_path'] for s in index}
unresolved = collections.Counter()


rule_parts = collections.defaultdict(list)
for (pt, num), r in rule_defs.items():
    rule_parts[num].append(r)


def cite_rule(uid, src, part, num):
    """Link a rule citation; a sub-number with no definition of its own links to its parent rule."""
    n, rel = num, 'cites_rule'
    while n.count('.') >= 1:
        if part is not None and (part, n) in rule_defs:
            link(uid, rule_defs[(part, n)], rel, src)
            return True
        if part is None:
            c = rule_parts.get(n, [])
            if len(c) == 1:
                link(uid, c[0], rel, src, 'INFERRED', 0.85)
                return True
            if c:
                for r in c:
                    link(uid, r, rel, src, 'AMBIGUOUS', 0.2)
                return True
        n, rel = (n[:-1] if n[-1].isalpha() else n.rsplit('.', 1)[0]), 'cites_rule_parent'
    if part is not None and cite_rule(uid, src, None, num):
        return True
    group = [k for k in rule_defs if k[1].startswith(num + '.') and (part is None or k[0] == part)]
    for k in sorted(group)[:1]:  # a group number that only has sub-rules
        link(uid, rule_defs[k], 'cites_rule_group', src, 'INFERRED', 0.75)
        return True
    return False


def resolve_path(ref, src):
    ref = ref.lstrip('./') if ref.startswith('./') else ref
    base = src.rsplit('/', 1)[0] if '/' in src else ''
    for cand in (ref, f'{base}/{ref}', f'.claude/{ref}', f'.claude/story-memory/{ref}', f'.claude/guardrails/{ref}',
                 f'.claude/story-memory/ledger-manuals/{ref}', f'.claude/skills/{ref}'):
        if cand in file_id:
            return file_id[cand]
    hits = by_name.get(ref.rsplit('/', 1)[-1], [])
    hits = [h for h in hits if h.endswith(ref)]
    return file_id[hits[0]] if len(hits) == 1 else None


for p, ln, uid, s in units:
    own = skill_of_file.get(p)
    used_rules = set()
    for m in PART_RULE.finditer(s):
        used_rules.add(m[2])
        if not cite_rule(uid, p, int(m[1]), m[2]):
            unresolved[(p, ln, f'Part {m[1]} Rule {m[2]}')] += 1
    for m in RULE.finditer(s):
        if m[1] in used_rules:
            continue
        lead = int(m[1].split('.')[0])
        part = own if own is not None and (own, m[1]) in rule_defs else lead if (lead, m[1]) in rule_defs else own if own is not None else None
        if not cite_rule(uid, p, part, m[1]):
            unresolved[(p, ln, f'Rule {m[1]}')] += 1
    paired = set()
    for m in PART_AREA.finditer(s):
        t = f'part_{m[1]}_area_{m[2]}'
        paired.add(m[2])
        link(uid, t, 'cites_area', p) if t in nodes else unresolved.update([(p, ln, m[0])])
    for m in SKILL_AREA.finditer(s):
        t = f'part_{skill_part.get(m[1])}_area_{m[2]}'
        paired.add(m[2])
        link(uid, t, 'cites_area', p) if t in nodes else unresolved.update([(p, ln, m[0])])
    for m in PART.finditer(s):
        if f'part_{m[1]}' in nodes:
            link(uid, f'part_{m[1]}', 'cites_part', p)
    if own is not None:
        for m in AREA.finditer(s):
            if m[1] not in paired and f'part_{own}_area_{m[1]}' in nodes:
                link(uid, f'part_{own}_area_{m[1]}', 'cites_area', p, 'INFERRED', 0.85)
    for m in CHECK.finditer(s):
        n = m[1] or m[2]
        if f'check_{n}' in nodes:
            link(uid, f'check_{n}', 'cites_check', p, *(() if m[1] else ('INFERRED', 0.75)))
    for m in COMMAND.finditer(s):
        t = f'command_{slug(m[1])}'
        if t in nodes:
            link(uid, t, 'cites_command', p)
    low = s.lower()
    for a in agents:
        if nodes[a]['label'] in low:
            link(uid, a, 'cites_agent', p)
    for sk in re.findall(r'[a-z]+(?:-[a-z]+)+', s):
        if sk in skills and skills[sk] in file_id:
            link(uid, file_id[skills[sk]], 'cites_file', p)
    for m in PATHISH.finditer(s):
        if is_project_archive(m[0]):
            continue
        t = resolve_path(m[0], p)
        if t:
            link(uid, t, 'cites_file', p)
        elif '/' in m[0] and not re.search(r'NNN|/N/|<|\bphase-N\b', s):
            unresolved[(p, ln, m[0])] += 1
    for kind, rx in CODES:
        for m in rx.finditer(s):
            v = next(g for g in m.groups() if g)
            link(uid, node(f'{kind}_{slug(v)}', f'{kind} {v}'), f'cites_{kind}', p)
    for m in ID_RE.finditer(s):
        if m[0] in csv_ids:
            link(uid, csv_ids[m[0]], 'references_id', p)
    for m in re.finditer(r'`([A-Z0-9]{2,5})`', s):  # short ids count only when written as code
        if m[1] in csv_ids:
            link(uid, csv_ids[m[1]], 'references_id', p)
    words = WORD.findall(s)
    i = 0
    while i < len(words):
        if words[i][0].isupper():
            for n in range(min(max_words, len(words) - i), 0, -1):
                e = names.get(tuple(words[i:i + n]))
                if e:
                    link(uid, e, 'mentions', p)
                    i += n - 1
                    break
        i += 1

# ---------- similar wording ----------
norm_first, toks = {}, {}
df = collections.Counter()
for p, ln, uid, s in units:
    w = [x.lower() for x in WORD.findall(s)]
    if len(w) < 8:
        continue
    key = ' '.join(w)
    if key in norm_first:
        link(uid, norm_first[key], 'duplicate_wording', p)
        continue
    norm_first[key] = uid
    toks[uid] = (set(w), p)
    df.update(set(w))
rare = {u: {t for t in w if 2 <= df[t] <= 40} for u, (w, _) in toks.items()}
post = collections.defaultdict(list)
for u, r in rare.items():
    for t in sorted(r):
        post[t].append(u)
made = collections.Counter()
for u, r in rare.items():
    if len(r) < 3:
        continue
    share = collections.Counter(v for t in sorted(r) for v in post[t] if v > u)
    for v, c in share.most_common(12):
        if c < 3 or made[u] >= 5:
            break
        j = c / len(r | rare[v])
        if j >= 0.5 and made[v] < 5:
            link(u, v, 'similar_wording', toks[u][1], 'INFERRED', 0.85 if j >= 0.7 else 0.65)
            made[u] += 1
            made[v] += 1

# ---------- merge graphify AI chunks ----------
ai = {'chunks': 0, 'bad': [], 'dropped_edges': 0, 'stale_concepts': 0}
at_line, at_hash = {}, {}


def line_key(t):
    return hashlib.sha1(t.encode('utf-8')).hexdigest()[:12]


text_of = {}
for p, ln, uid, t in units:
    at_line.setdefault((p, ln), uid)
    at_hash.setdefault((p, line_key(t)), uid)
    text_of[uid] = t
hyper = []
if '--skip-ai' not in sys.argv:
    # anchors.json remembers the text each AI concept was read from, so a moved line is followed
    # and a removed one is not mistaken for whatever now sits on that line number
    apath = f'{WORK}/anchors.json'
    anchors = json.load(open(apath, encoding='utf-8')) if os.path.exists(apath) else {'merged': [], 'nodes': {}}
    archive_nodes = {nid for nid, anchor in anchors['nodes'].items() if is_project_archive(anchor[0])}
    for nid in archive_nodes:
        del anchors['nodes'][nid]
    excluded_anchors = archive_nodes.copy()
    merged = set(anchors['merged'])
    pending = []
    for c in sorted(glob.glob(f'{WORK}/out/*.json')) + sorted(glob.glob(f'{WORK}/delta/*.json')):
        rel = os.path.relpath(c, WORK).replace('\\', '/')
        try:
            d = json.load(open(c, encoding='utf-8'))
            for n in d['nodes']:
                nid = n['id']
                src = n.get('source_file', '')
                if is_project_archive(src):
                    archive_nodes.add(nid)
                    continue
                if nid in nodes and nid not in anchors['nodes']:
                    continue
                m = re.search(r'line\s+(\d+)', str(n.get('source_location') or ''))
                by_line = at_line.get((src, int(m[1]))) if m else None
                known = anchors['nodes'].get(nid)
                if (rel not in merged or nid in excluded_anchors) and by_line:
                    known = anchors['nodes'][nid] = [src, line_key(text_of[by_line])]
                at = at_hash.get((known[0], known[1])) if known else None
                if known and not at:
                    ai['stale_concepts'] += 1
                node(nid, n.get('label', nid), n.get('file_type', 'concept'), src, n.get('source_location'))
                if at or src in file_id:
                    link(nid, at or file_id[src], 'stated_at', src)
            pending.extend(e for e in d.get('edges', []) if not is_project_archive(e.get('source_file', '')))
            hyper.extend(e for e in d.get('hyperedges', []) if not is_project_archive(e.get('source_file', '')))
            ai['chunks'] += 1
            merged.add(rel)
        except Exception as e:
            ai['bad'].append(f'{os.path.basename(c)}: {e}')
    for e in pending:
        a, b = e.get('source'), e.get('target')
        if a in nodes and b in nodes:
            link(a, b, e.get('relation', 'references'), e.get('source_file', ''),
                 e.get('confidence', 'INFERRED'), e.get('confidence_score', 0.65))
        else:
            ai['dropped_edges'] += 1
    anchors['merged'] = sorted(merged)
    json.dump(anchors, open(apath, 'w', encoding='utf-8', newline='\n'), sort_keys=True, indent=0)

# ---------- structured sources and remaining link types ----------
M = '.claude/canon-manifest'
for row in json.loads(read(f'{M}/dependency-graph.json')):
    a, b = f"part_{row['dependent_part']}", f"part_{row['authority_part']}"
    for x, n in ((a, row['dependent_part']), (b, row['authority_part'])):
        node(x, f'Part {n}')
    link(a, b, 'depends_on_' + row['strength'].lower(), f'{M}/dependency-graph.json')
for s in index:
    for a in s['areas']:
        me = f"part_{s['part']}_area_{a['area']}"
        for r in a.get('related', []):
            t = skill_part.get(r.get('consolidated'))
            t = f"part_{t}_area_{r['area']}" if r.get('area') is not None else f'part_{t}'
            if me in nodes and t in nodes:
                link(me, t, 'related', f'{M}/skill-index.json')
for row in json.loads(read(f'{M}/domain-map.json')):
    d = node(f"domain_{slug(row['domain'])}", row['domain'], 'concept', f'{M}/domain-map.json')
    link(d, node(f"part_{row['authority_part']}", f"Part {row['authority_part']}"), 'governed_by', f'{M}/domain-map.json')
for row in json.loads(read(f'{M}/ledger-architecture-map.json')):
    for folder in re.findall(r'ledger-[a-z\-]+', row['ledger_folder']):
        lf = node(f'ledger_{slug(folder)}', folder, 'concept', f'{M}/ledger-architecture-map.json')
        for n in re.findall(r'Part (\d+)', row['governing_parts'] + ' ' + row['template_source']):
            link(lf, node(f'part_{n}', f'Part {n}'), 'governed_by', f'{M}/ledger-architecture-map.json')
        for p in files:
            if p.startswith(f'.claude/story-memory/{folder}/'):
                link(lf, file_id[p], 'contains', p)
for p in files:
    m = re.match(r'\.agents/skills/source-command-([^/]+)/', p)
    if m and f'command_{slug(m[1])}' in nodes:
        link(file_id[p], f'command_{slug(m[1])}', 'wraps', p)
    m = re.match(r'\.codex/agents/(.+)\.toml$', p)
    if m and f'agent_{slug(m[1])}' in nodes:
        link(file_id[p], f'agent_{slug(m[1])}', 'wraps', p)
# command codes (C-42), learned from the file that declares them
codes = {}
for p in text_files:
    m = re.match(r'\.claude/commands/(.+)\.md$', p)
    if m:
        d = re.search(r'(?:canon command|Command)[^\n]{0,60}?\((C-\d+)\)', read(p)) or re.search(r'\bCommand (C-\d+)\b', read(p)[:600])
        if d:
            codes.setdefault(d[1], f'command_{slug(m[1])}')
heads = collections.defaultdict(dict)
for p, ln, uid, t in units:
    m = re.match(r'^#{2,4}\s+Section\s+(\d+)\b', t)
    if m:
        heads[p].setdefault(m[1], uid)
for p, ln, uid, t in units:
    for c in re.findall(r'\bC-\d+\b', t):
        if c in codes:
            link(uid, codes[c], 'cites_command', p)
    for n in re.findall(r'(?:\bSection\s+|§)(\d+)\b', t):
        if n in heads.get(p, {}):
            link(uid, heads[p][n], 'cites_section', p, 'INFERRED', 0.85)
for name in json.loads(read('.claude/story-memory/ledger-manuals/names.json')):
    n = node(f'movename_{slug(name)}', name, 'concept', '.claude/story-memory/ledger-manuals/names.json')
    link(file_id['.claude/story-memory/ledger-manuals/names.json'], n, 'contains')
    if f'entity_{slug(name)}' in nodes:
        link(n, f'entity_{slug(name)}', 'same_as')
for p in csv_files:  # tables with no id column still get their rows
    data = list(csv.reader(read(p).splitlines()))
    if data and data[0] and not data[0][0].strip().lower().endswith('_id'):
        for ln, row in enumerate(data, start=1):
            if any(c.strip() for c in row):
                link(file_id[p], node(f's_{slug(p)}_{ln}_0', ' | '.join(c for c in row if c)[:400], 'document', p, f'L{ln}'), 'contains', p)
# Python structure, by graphify's own AST extractor, where graphify is installed (lookups do not use it)
try:
    from graphify.extract import extract
except ImportError:
    extract = None
if extract:
    from pathlib import Path
    py = [Path(ROOT) / p for p in files if p.endswith('.py')]
    ast = extract(py, cache_root=Path(WORK) / 'ast-cache', root=Path(ROOT)) if 'root' in extract.__code__.co_varnames else extract(py, cache_root=Path(WORK) / 'ast-cache')
    for n in ast['nodes']:
        src = str(n.get('source_file', '')).replace('\\', '/').replace(ROOT + '/', '')
        node('ast_' + n['id'], n.get('label', n['id']), 'code', src, n.get('source_location'))
        if src in file_id:
            link(file_id[src], 'ast_' + n['id'], 'contains', src)
    for e in ast['edges']:
        a, b = 'ast_' + e['source'], 'ast_' + e['target']
        if a in nodes and b in nodes:
            link(a, b, e.get('relation', 'references'), '', e.get('confidence', 'EXTRACTED'), e.get('confidence_score', 1.0))

# ---------- checks and output ----------
links = [l for l in links if l['source'] in nodes and l['target'] in nodes]
if '--skip-ai' not in sys.argv:
    archive_only = archive_nodes.difference(nodes)
    hyper = [e for e in hyper if not archive_only.intersection(e['nodes'])]
touched = {l['source'] for l in links} | {l['target'] for l in links}
contained = {l['target'] for l in links if l['relation'] == 'contains'}
# Not breaks: examples, templates, optional or output files, and files the text says were never made
EXPECTED = re.compile(r'found/found-|characters-ext\.csv|azure-sky-address\.md|iron-dawn\.md|starward-saga-complete\.md'
                      r'|chapter-001/area-\d|REPO_ROOT/|canon-graph/|graphify-work/|chapter-004-build-plan-names|(?:part|section)-N')
sorted_refs = [[], [], []]
for key in sorted(unresolved):
    old = ('/session-log/' in key[0] or '/agent-memory/' in key[0]
           or key[0].startswith('.claude/story-memory/verified-reads/'))
    sorted_refs[1 if old else 2 if EXPECTED.search(key[2]) else 0].append(key)
report = {
    'files': len(files), 'csv_files': len(csv_files), 'sentence_units': len(units),
    'csv_row_ids': len(csv_ids), 'ledger_names': len(names), 'nodes': len(nodes), 'links': len(links),
    'links_by_relation': dict(collections.Counter(l['relation'] for l in links).most_common()),
    'units_without_container': sum(1 for u in units if u[2] not in contained),
    'isolated_nodes': len(set(nodes) - touched), 'ai': ai,
    'unresolved_references': len(sorted_refs[0]), 'history_references': len(sorted_refs[1]),
    'expected_references': len(sorted_refs[2]),
}
os.makedirs(OUT, exist_ok=True)
with open(f'{OUT}/graph.json', 'w', encoding='utf-8') as fh:
    json.dump({'directed': False, 'multigraph': False, 'graph': {}, 'nodes': list(nodes.values()),
               'links': links, 'hyperedges': hyper}, fh, ensure_ascii=False, separators=(',', ':'))
json.dump(report, open(f'{OUT}/report.json', 'w', encoding='utf-8', newline='\n'), indent=1)
for name, rows_ in zip(('unresolved', 'history', 'expected'), sorted_refs):
    with open(f'{OUT}/{name}.tsv', 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('file\tline\treference\n')
        for (p, ln, r) in rows_:
            fh.write(f'{p}\t{ln}\t{r}\n')
print(json.dumps(report, indent=1))

import export_lookups  # writes canon-graph/lookup/ from the graph just built
export_lookups.write(nodes, links, ROOT)
