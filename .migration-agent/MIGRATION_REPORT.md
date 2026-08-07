# Migration Report — [dev john_hodson] dev-sandbox-migration-agent-classic (job 342818433504785)

**Status: BLOCKED**

## Source Identity

| Field | Value |
|-------|-------|
| Job ID | 342818433504785 |
| Job name | [dev john_hodson] dev-sandbox-migration-agent-classic |
| Deployment | BUNDLE (`sandbox-migration-agent`, target `dev`) |
| Resource key | `classic_job` |
| Tasks | 1 (`summarize_numbers` — spark_python_task) |
| Compute | inline new_cluster: DBR 15.4.x-scala2.12, i3.xlarge, 1 worker |

## Compatibility Check

No hard blockers from on-demand compatibility check:
- No caching APIs
- No global temporary views
- No DBFS mount-management calls
- Python language (no Scala/R)

## Code Analysis

**Source:** `src/summarize_numbers.py`

The code uses only Spark Connect–compatible DataFrame APIs (`SparkSession.builder.getOrCreate()`, `spark.range()`, `functions.sum()`, `.show()`). No RDD, SparkContext, JVM accessors, or storage-access findings.

- **spark-connect:** No incompatibilities found — serverless-ready.
- **serverless-storage-access:** No in-scope storage calls — no findings.

## Infrastructure Translation (Plan Mode)

### Compute reference `e50bcc` (task: `summarize_numbers`)

| Leaf | Category | Disposition | Output |
|------|----------|-------------|--------|
| `new_cluster.spark_version` = `15.4.x-scala2.12` | DBR_VERSION | artifact | `environment_version: "2"` |
| `new_cluster.performance_signals` = `{}` | PERFORMANCE_MODE_SIGNALS | suggestion | `performance_mode: STANDARD` |
| `new_cluster.spark_conf` = `{"spark.sql.shuffle.partitions":"8"}` | SPARK_CONF | **blocker** | `unsafe_spark_conf` — not on curated safe-to-ignore list |

### Workspace leaves

| Leaf | Category | Disposition | Output |
|------|----------|-------------|--------|
| Global init script `20D31ADE19C07F6F` (`pip install cowsay`) | INIT_SCRIPT | artifact (withheld) | Would produce `requirements_file` with `cowsay` |

## Blocker

**`spark.sql.shuffle.partitions: "8"`** — The migration agent cannot establish that removing this Spark conf preserves workload behavior. It is not on the current curated safe-to-ignore list.

**Prerequisite to clear:** Remove the setting from the cluster spec in `resources/classic_job.yml` if it is unnecessary, or move it to session-level configuration in the Python source (`spark.conf.set("spark.sql.shuffle.partitions", "8")`) before re-running the migration.

## Changes Made

- Added `.migration-agent/BLOCKED.md` documenting the blocker and prerequisites.
- Added `.migration-agent/MIGRATION_REPORT.md` (this file).

## Production Actions NOT Performed

- No bundle deployment or validation (blocked).
- No code edits applied.
- No environment or requirements file created.
- No job configuration changes.
- No workspace/account mutations.
