"""The one command to run after anything in the repository is written: rebuild the graph and its
lookups, correct the canon index line ranges, and check the result. No AI, no network.
Usage: python -X utf8 canon-graph/scripts/refresh.py      Exit code 1 means a check failed."""
import json, os, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
for script in ('canon_linker.py', 'update_index.py', 'verify.py'):
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(here, script)], capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        print(r.stdout[-2000:], r.stderr[-4000:])
        sys.exit(f'refresh failed in {script}')
rep = json.load(open(os.path.join(here, '..', 'report.json'), encoding='utf-8'))
print(f"graph refreshed: {rep['nodes']} nodes, {rep['links']} links, unresolved references in live files: {rep['unresolved_references']}")
if rep['unresolved_references']:
    print('see canon-graph/unresolved.tsv')
