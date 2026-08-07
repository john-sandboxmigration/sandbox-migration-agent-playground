# Migration Report

## Source

- **Job**: [dev john_hodson] dev-sandbox-migration-agent-classic
- **Job ID**: 342818433504785
- **Deployment**: BUNDLE (repo-owned)
- **Bundle resource**: `classic_job` (target: `dev`)

## Changes

### Compute (resources/classic_job.yml)

| Field | Before | After |
|-------|--------|-------|
| Task compute | `new_cluster` (DBR 15.4, i3.xlarge, 1 worker) | Serverless environment `Default` |
| Environment version | N/A | `"2"` (Python 3.11) |
| Task libraries | `pypi: pandas==2.2.3` on `libraries[]` | `pandas==2.2.3` in environment dependencies |
| Global init script deps | `pip install cowsay` via init script | `-r ../requirements/global_init_script-29b4e6.txt` |
| Performance target | N/A (classic) | `STANDARD` |

### New files

- `requirements/global_init_script-29b4e6.txt` — captures `cowsay` dependency from workspace global init script `20D31ADE19C07F6F`

### Code

No changes. `src/summarize_numbers.py` is fully Spark Connect compatible.

## Rationale

- **environment_version "2"**: deterministic mapping from DBR 15.4.x (major 15 → "2", Python 3.11)
- **performance_target STANDARD**: no instance pools on the source cluster, so no latency-sensitivity signal; STANDARD is the cost-efficient default
- **Requirements file**: the workspace global init script's `pip install cowsay` is captured in a repository-owned requirements file, referenced via `-r` in the environment spec
- **pandas==2.2.3**: task-level library moved into the same environment's dependencies list

## Blockers / Follow-ups

None.

## Validation

```
databricks bundle validate --target dev
Validation OK!
```

## Not performed (read-only boundary)

- Bundle deployment (`databricks bundle deploy`)
- Job execution or test run
- Workspace/account mutations (usage policies, package repository settings)
