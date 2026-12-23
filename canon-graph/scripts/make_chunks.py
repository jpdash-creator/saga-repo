import os

from graph_scope import is_project_archive

ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace('\\','/'); W=ROOT+'/canon-graph/ai-extract'; CAP=140_000
files=[]
for r,dirs,fs in os.walk(ROOT):
    relative = os.path.relpath(r, ROOT)
    dirs[:]=sorted(d for d in dirs if d not in {'.git','__pycache__','node_modules','canon-manifest','canon-graph','graphify-out'}
                   and not is_project_archive(os.path.join(relative, d)))
    for f in sorted(fs):
        p=os.path.relpath(os.path.join(r,f),ROOT).replace('\\','/')
        if os.path.splitext(f)[1].lower() in ('.csv','.png','.svg','.py','.pyc','.stackdump') or f=='names.json': continue
        files.append(p)
segs=[]   # (path, first_line, last_line, bytes)
for p in files:
    L=open(f'{ROOT}/{p}',encoding='utf-8',errors='ignore').read().split('\n')
    a=0; size=0
    for i,l in enumerate(L):
        n=len(l.encode())+1
        if size and size+n>CAP: segs.append((p,a+1,i,size)); a=i; size=0
        size+=n
    segs.append((p,a+1,len(L),size))
chunks=[[]]; cur=0
for s in segs:
    if chunks[-1] and (cur+s[3]>CAP or len(chunks[-1])>=25): chunks.append([]); cur=0
    chunks[-1].append(s); cur+=s[3]
for f in os.listdir(f'{W}/chunks'): os.remove(f'{W}/chunks/{f}')
for i,c in enumerate(chunks,1):
    open(f'{W}/chunks/{i:03}.tsv','w',encoding='utf-8',newline='\n').write(''.join(f'{p}\t{a}\t{b}\n' for p,a,b,_ in c))
print('files',len(files),'segments',len(segs),'chunks',len(chunks),'MB',sum(s[3] for s in segs)/1e6)
