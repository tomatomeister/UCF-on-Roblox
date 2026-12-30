# UCF Campus Explorer

- Start with `PROGRESS.md`, then read only the relevant README, validation notes, generator, and cached references. The latest Studio-tested checkpoint is 1.31-F; preserve its tested preview and historical archives. The current development checkpoint is recorded in PROGRESS.md.
- Work from `/home/ai-dev/projects/ucf`. Use `.venv-linux/bin/python` and `.venv-linux/bin/rojo` (7.7.1). Run `./setup-linux.sh` if the environment needs repair. No sudo or Studio installation.
- Edit existing generators and Luau modules. Preserve metric coordinates (3.57 studs/m, X east, Z south), evidence labels, and existing geometry. Reuse the research cache. Avoid full-tree scans and new geographic fetches for routine work.
- Use `.venv-linux/bin/python dev.py package --building AREA_ID` for isolated building changes; repeat the option for multiple buildings. For Student Union interior-only work append `--union-interior` to preserve its completed shell exactly. Review and copy back only the selected models and inventory changes. Use `dev.py package --full` for coupled terrain, site, parking, footprint or navigation changes. See README for scope and staged outputs.
- `dev.py build` assembles existing generated models; `dev.py validate` runs the offline checks; `dev.py package` creates a candidate place, guides, ZIPs and checksums. Successful builds automatically refresh the ignored root `UCF-Latest.rbxl`. Keep generated candidates separate from tested previews. Studio Edit/Play checks require a supported remote workstation. Never label offline checks as Studio playtests.
- Preserve `cache/`, `references/`, `release/`, `previews/`, all archives and the Mac environment. Avoid publishing, purchases and public services. Keep private research assets out of Git and packages according to existing project rules.
- Update `PROGRESS.md` with the latest version, changed files, evidence, tests, known limitations and next task. Commit reviewed source changes and push to the configured origin when authorized.
CHECKPOINT AND RECOVERY REQUIREMENTS
- Commit and push verified changes to GitHub after each completed milestone.
- Do not wait until the entire goal is complete.
- Update PROGRESS.md before each commit with completed work, outstanding tasks, blockers, and next steps.
- Create checkpoints at least every 15 minutes when meaningful changes have been made.
- Never commit credentials, secrets, or large cached files.
- If interrupted by a usage limit, the next session must be able to resume from the latest checkpoint without repeating work.
Architectural milestones require measurable visual improvements
supported by before-and-after renders and real-world reference
comparisons. Passing automated validation alone does not
constitute completion.

## graphify

Use Graphify 0.9.137 or compatible with the project skill in `.codex/skills/graphify/`. Run `graphify update .` from the repository root for initial setup and subsequent source changes. The CLI uses its own Python environment. Keep `.graphifyignore` source-only, including when using the skill. The checked-in graph is portable. Each checkout builds its own local cache, report and HTML view.

For a refactor that removes symbols, review the reduction and use `graphify update . --force` if the shrink check blocks the rebuild. Check the update warnings before relying on Luau symbol coverage. The AST parser can miss definitions and calls in partially parsed scripts.

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

### Practical Graphify workflow

- Start repository exploration, symbol discovery, dependency analysis and searches for reusable implementations with Graphify. Choose the narrowest lookup that answers the question. Read the result before deciding which source lines to inspect. For example, before adding a furniture helper, locate an existing equivalent and check how another room uses it.
- Before changing a shared system, use the relevant relationship query to identify affected components. Use `callers` for consumers, `callees` for dependencies, `importers` for module users, or `path` or `chain` to trace a change across components. Use the results to decide whether to change the shared implementation or a local caller and which affected behavior to validate.
- If a result is truncated, narrow the question to a file or symbol. If results are missing, ambiguous or incomplete, use focused source searches and inspect the relevant definitions, imports and call sites. This is especially important for Luau and aliased imports. A missing graph edge alone does not establish that a symbol is unused.
- Reuse relevant results while the code is unchanged. Stop exploring once the implementation choice and affected scope are clear. Avoid redundant queries, broad file reads and query quotas. After meaningful source changes, refresh the graph as directed below. A refresh maintains the index and does not replace pre-edit analysis.

Rules:
- When graphify-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `graphify def NAME`, `graphify callers NAME` / `graphify callees NAME` (add `--depth 3` for callers of callers), `graphify chain FROM TO`, `graphify importers FILE`, `graphify tests NAME`, or `graphify outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `graphify query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
