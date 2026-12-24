import json,csv,os,re,collections,random

from graph_scope import is_character_kit_table, is_project_archive

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
g=json.load(open('canon-graph/graph.json',encoding='utf-8'))
N={n['id']:n for n in g['nodes']}; L=g['links']
print('duplicate node ids',len(g['nodes'])-len(N))
print('dangling links',sum(1 for l in L if l['source'] not in N or l['target'] not in N))
archived = sum(is_project_archive(x.get('source_file', '')) for group in ('nodes', 'links', 'hyperedges') for x in g[group])
print('graph entries sourced from project archives', archived)
# every CSV first-column id has a row node
miss=0; total=0
kit_locations={(n['source_file'],n['source_location'],n['label']) for n in N.values() if n['id'].startswith('row_kit_')}
files=[]
for r,d,f in os.walk('.'):
    d[:]=[x for x in d if x not in {'.git','__pycache__','canon-graph','node_modules'} and not is_project_archive(os.path.join(r, x))]
    files+=[os.path.join(r,x)[2:].replace('\\','/') for x in f]
for p in files:
    if p.endswith('.csv'):
        rows=list(csv.reader(open(p,encoding='utf-8-sig').read().splitlines()))
        if rows and rows[0] and rows[0][0].strip().lower().endswith('_id'):
            is_kit=is_character_kit_table(rows[0])
            for ln,x in enumerate(rows[1:],start=2):
                if x and x[0].strip():
                    total+=1
                    if is_kit:
                        miss+=(p,f'L{ln}',x[0].strip()) not in kit_locations
                    else:
                        k='row_'+re.sub(r'[^\w]+','_',x[0].strip().casefold()).strip('_')
                        miss+=k not in N or N[k]['label']!=x[0].strip()
print('csv rows',total,'without their own id node',miss)
# every non-blank markdown line has a unit
have={(n['source_file'],n['source_location']) for n in N.values() if n['id'].startswith(('s_','sec_'))}
gap=0;lines=0
for p in files:
    if p.endswith(('.md','.toml','.html','.py','.txt')) and not p.startswith('.claude/canon-manifest/'):
        for i,l in enumerate(open(p,encoding='utf-8-sig',errors='replace').read().split('\n'),1):
            s=l.strip()
            if s and not set(s)<=set('-|:=*_ `#'):
                lines+=1; gap+=(p,f'L{i}') not in have
print('text lines',lines,'with no node',gap)
idx=json.load(open('.claude/canon-manifest/skill-index.json',encoding='utf-8'))
bad=badend=0
for s in idx:
    t=open(s['output_path'],encoding='utf-8').read().rstrip('\n').split('\n')
    heads=[]; fence=False  # a '#' line inside a ``` block is not a heading (as in canon_linker.py)
    for i,l in enumerate(t,1):
        if l.strip().startswith('```'): fence=not fence
        elif not fence and re.match(r'#{1,2}\s',l): heads.append(i)
    for a in s['areas']:
        bad+=not re.match(rf"## Area {a['area']}\b",t[a['start_line']-1])
        badend+=a['end_line']!=next((i-1 for i in heads if i>a['start_line']),len(t))
print('index start lines wrong',bad)
print('index end lines wrong',badend)
if archived or miss or gap or bad or badend or sum(1 for l in L if l['source'] not in N or l['target'] not in N): raise SystemExit(1)
for rel in ('mentions','similar_wording','cites_rule','stated_at','references_id'):
    c=[l for l in L if l['relation']==rel]
    for l in random.Random(7).sample(c,3):
        print(rel,'|',N[l['source']]['label'][:110],'->',N[l['target']]['label'][:110])
