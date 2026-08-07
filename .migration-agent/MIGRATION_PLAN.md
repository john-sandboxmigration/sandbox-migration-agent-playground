## Migration plan — [dev john_hodson] dev-sandbox-migration-agent-classic (job 342818433504785)

Classic compute to serverless.

### Overview

- **Tasks** — 1 (spark_python_task)
- **Compute** — 1 inline new_cluster · DBR 15.4 LTS · 1 worker (i3.xlarge)

### Plan

1. **Compute** — DBR 15.4 maps to environment_version `"2"`. The global init script installs `cowsay` via pip; this becomes a requirements file (`requirements/global_init_script-29b4e6.txt`). The task-level `pandas==2.2.3` library moves into the environment dependencies. No instance pools → performance target = STANDARD (recommended).

2. **Code** — no code changes needed. The source (`src/summarize_numbers.py`) uses only `SparkSession`, `spark.range()`, `functions.sum()`, and `show()` — all Spark Connect compatible, no storage access concerns.

3. **Switch to serverless** — replace the `new_cluster` definition and `libraries` with a serverless environment. Schedule, queue settings, max concurrent runs, and tags stay the same.

### Approval

Ready to proceed — single task, clean code, straightforward compute translation.
