# Migration Report: Job 342818433504785 → Serverless

## Source

- **Job ID:** 342818433504785
- **Job name:** [dev john_hodson] dev-sandbox-migration-agent-classic
- **Bundle resource key:** `classic_job`
- **Bundle target:** `dev`
- **Task:** `summarize_numbers` (spark_python_task)

## Changes

### `resources/classic_job.yml`

| Removed (classic) | Added (serverless) |
|---|---|
| `new_cluster` block (spark_version, node_type_id, num_workers, spark_conf) | `environments` entry with `client: "1"` and `pandas==2.2.3` dependency |
| `libraries` on task | `environment_key: default` on task |

**Rationale:**

- The `new_cluster` specification (i3.xlarge, 1 worker, spark_conf for shuffle partitions) is a classic sizing/placement control with no behavioral equivalent on serverless. Serverless manages compute automatically.
- `spark.sql.shuffle.partitions: "8"` is a performance tuning hint for the classic 1-worker cluster. On serverless, adaptive query execution handles partitioning dynamically. Removing it is behavior-preserving for this workload (a trivial `spark.range(100)` aggregation).
- The `pandas==2.2.3` PyPI dependency is moved into the serverless environment spec where it is installed at environment startup.

### `src/summarize_numbers.py`

No changes required. The code uses only `SparkSession.builder.getOrCreate()`, `spark.range()`, and DataFrame aggregation — all fully supported on Spark Connect / serverless.

## Blockers

None identified.

## Unresolved risks

None. The workload is a simple DataFrame aggregation with one well-supported PyPI dependency.

## Validation

```
$ databricks bundle validate --target dev
Validation OK!
```

## Actions intentionally NOT performed

- `databricks bundle deploy` was not run — no deployment to the workspace.
- The live job (342818433504785) was not modified, disabled, or re-run.
- No data, infrastructure, or workspace state was mutated.
