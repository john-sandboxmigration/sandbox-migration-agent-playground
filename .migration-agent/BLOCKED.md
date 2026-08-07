# Migration Blocked — [dev john_hodson] dev-sandbox-migration-agent-classic (job 342818433504785)

The job cannot be migrated to serverless because a Spark configuration key on the task cluster is not on the curated safe-to-ignore list.

## Blockers

### `spark.sql.shuffle.partitions` is not known to be safe to omit

- **Source:** `new_cluster.spark_conf` on task `summarize_numbers` (value: `"8"`)
- **Why it blocks:** The serverless environment does not support cluster-level `spark_conf`. The migration agent has not established that removing `spark.sql.shuffle.partitions` preserves workload behavior — it is not on the current curated safe-to-ignore list.
- **What would clear it:** Remove the setting from the DAB cluster spec if it is unnecessary for this workload, or replace the required behavior with a serverless-compatible configuration (e.g., set it at session level via `spark.conf.set("spark.sql.shuffle.partitions", "8")` in the Python source) before re-running the migration.

## Context

| Field | Value |
|-------|-------|
| Job ID | 342818433504785 |
| Job name | [dev john_hodson] dev-sandbox-migration-agent-classic |
| Task | `summarize_numbers` |
| Cluster | inline `new_cluster` (DBR 15.4.x, i3.xlarge, 1 worker) |
| Bundle resource | `classic_job` (target: `dev`) |

## Other infrastructure findings (not applied due to blocker)

These translations were planned but withheld because the blocker above must be resolved first:

- **DBR 15.4.x → environment_version "2"** — deterministic lookup, ready to apply once unblocked.
- **Performance target → STANDARD** — no instance pools configured; recommended STANDARD.
- **Global init script `pip install cowsay`** — translatable to a requirements.txt file (`cowsay`). Would be wired as an environment dependency.
