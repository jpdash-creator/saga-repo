# Canon graph

A generated lookup aid. It is not canon: when it disagrees with a file, the file stands.

| File | What it is |
|---|---|
| `graph.json` | The graph, in graphify's format. Committed through Git LFS (about 270 MB); run `git lfs pull` if it is only a small pointer file. |
| `report.json` | Counts from the last build. |
| `unresolved.tsv` | References in live files that lead nowhere: file, line, reference. |
| `history.tsv` | The same, for session logs, agent memory and verified-read records. |
| `expected.tsv` | Examples, templates, optional and output files: not breaks. |
| `scripts/` | The linker, the index updater, the checker and the AI pass prompt. |
| `ai-extract/` | The saved graphify AI results and the chunk lists. |

It holds a node for every sentence, table row, code line and first-column CSV id, and links them to
the Parts, Areas, Rules, checks, commands, files, ids and ledger names they cite. Links from the
graphify AI pass are marked `INFERRED` or `AMBIGUOUS` when they are not stated in the text.

## Query

```powershell
E:\dev-tools\graphify-venv\Scripts\graphify.exe explain "Part 44 Area 4" --graph E:\Code\saga-repo\canon-graph\graph.json
```

`path "A" "B"` and `query "question"` work the same way. A load takes about 40 seconds.

## Rebuild after files change

```powershell
E:\dev-tools\graphify-venv\Scripts\python.exe -X utf8 E:\Code\saga-repo\canon-graph\scripts\canon_linker.py
```

```powershell
E:\dev-tools\graphify-venv\Scripts\python.exe -X utf8 E:\Code\saga-repo\canon-graph\scripts\update_index.py
```

The first rebuilds the exact links and re-merges the saved AI results; it uses no AI and takes about
a minute. The second refreshes the line ranges and `cites` lists in `skill-index.json`. The AI results
in `ai-extract/out/` date from 2026-12-14; new concepts need a new AI pass.
