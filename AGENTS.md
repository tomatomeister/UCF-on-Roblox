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
