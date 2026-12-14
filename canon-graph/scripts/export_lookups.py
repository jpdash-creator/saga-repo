"""Line-based lookup files of the canon graph, for any tool that can only search text.
Each line: key <TAB> relation <TAB> file:line. Sorted, so an unchanged repo gives unchanged files.
Session logs, agent memory and temp drafts are left out: they are not canon."""
import collections, os, re, shutil

LEFT_OUT = ('.claude/story-memory/session-log/', '.claude/agent-memory/', '.claude/temp/', 'temp/', '.claude/docs/')


def write(nodes, links, root):
    out = f'{root}/canon-graph/lookup'
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(f'{out}/ids')
    files = collections.defaultdict(set)

    def where(n):
        loc = str(n.get('source_location') or '')
        return n['source_file'] + (':' + loc[1:] if re.fullmatch(r'L\d+', loc) else '')

    def add(name, key, rel, at):
        if at and not at.startswith(LEFT_OUT):
            clean = ' '.join(str(key).split())[:160]
            files[name].add(f'{clean}\t{rel}\t{at}')

    def ids_file(key):
        return 'ids/' + (re.sub(r'[^A-Za-z0-9]', '', key.split('-')[0])[:6] or 'other')

    stated = {l['source']: nodes[l['target']] for l in links if l['relation'] == 'stated_at'}
    kind = [('rule_', 'rules'), ('check_', 'checks'), ('command_', 'commands'), ('agent_', 'agents'),
            ('entity_', 'names'), ('law_', 'codes'), ('threshold_', 'codes'), ('layer_', 'codes'),
            ('element_', 'codes'), ('chapter_ref_', 'codes'), ('amendment_', 'codes'), ('file_', 'files')]

    def target_file(i):
        if re.fullmatch(r'part_\d+_area_\d+', i):
            return 'areas'
        if re.fullmatch(r'part_\d+', i):
            return 'parts'
        return next((f for p, f in kind if i.startswith(p)), None)

    def key_of(i, f):
        n = nodes[i]
        if f in ('areas', 'parts'):
            t = i.split('_')
            return f'Part {t[1]}' + (f' Area {t[3]}' if len(t) > 3 else '')
        if f == 'checks':
            return 'Check ' + i.split('_')[1]
        return n['source_file'] if f == 'files' else n['label']

    for l in links:
        a, b, rel = l['source'], l['target'], l['relation']
        na, nb = nodes[a], nodes[b]
        if rel in ('similar_wording', 'duplicate_wording', 'stated_at'):
            continue
        if b.startswith('row_'):
            add(ids_file(nb['label']), nb['label'], 'row' if rel == 'contains' else 'referenced-by',
                where(nb) if rel == 'contains' else where(na))
            continue
        if rel == 'contains':
            continue
        if a.startswith(('s_', 'sec_', 'file_', 'row_')):
            f = target_file(b)
            if f:
                add(f, key_of(b, f), 'defines' if rel == 'defined_in' else rel, where(na))
        elif rel == 'defined_in' or rel == 'recorded_in':
            f = target_file(a)
            if f:
                add(f, key_of(a, f), 'defines' if rel == 'defined_in' else 'record', where(nb))
        elif rel.startswith(('depends_on', 'related', 'governed_by')) and target_file(a) in ('areas', 'parts'):
            add(target_file(a), key_of(a, target_file(a)), rel + ' ' + (key_of(b, target_file(b)) if target_file(b) else nb['label']),
                na['source_file'] or nb['source_file'])
        elif a in stated:  # an AI concept and what it connects to
            sn = stated[a]
            add('concepts', na['label'], f"{rel} {nb['label']}"[:200] + ('' if l['confidence'] == 'EXTRACTED' else ' (inferred)'), where(sn))
    for i, n in stated.items():
        if i in nodes and not i.startswith(('part_', 'check_', 'command_', 'agent_')):
            add('concepts', nodes[i]['label'], 'stated-at', where(n))
    for name, lines in files.items():
        with open(f'{out}/{name}.tsv', 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('\n'.join(sorted(lines)) + '\n')
    print(f'lookup: {len(files)} files, {sum(map(len, files.values()))} lines')
