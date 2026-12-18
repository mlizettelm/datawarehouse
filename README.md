# Hospital Data Warehouse | Snowflake & AWS

An end-to-end **academic and teaching data engineering project** by María Lizette López Muñoz. The project simulates a hospital's analytical data warehouse using synthetic transactional CSV files. It explores two ingestion strategies, data cleaning, dimensional modeling, incremental processing, and analytical data marts.

The hospital and its data are fictional. This is a learning and portfolio project, not a production healthcare system.

## Business problem

A hospital needs consolidated information about appointments, medical consultations, procedures, hospital admissions, room utilization, and patient profiles. Operational data is distributed across transactional files. The proposed warehouse organizes that information into a consistent analytical model for management reporting.

A complementary case explores how consultation volume, revenue and appointment attendance could inform medical office rent decisions using an illustrative set of business rules.

## Architecture

```mermaid
flowchart LR
    CSV["Synthetic transactional CSVs"]
    CSV --> INT["Snowflake internal stage"]
    CSV --> S3["Amazon S3 external stage"]
    INT --> COPY["Scheduled COPY INTO"]
    S3 --> PIPE["Snowpipe auto-ingest"]
    COPY --> RAW["RAW · 10 source tables"]
    PIPE --> RAW
    RAW --> STREAMS["Append-only streams"]
    STREAMS --> CLEAN["CLEAN · Typed and deduplicated"]
    CLEAN --> DW["DIMENSIONAL · Facts and dimensions"]
    DW --> MART["DATAMART · Dynamic tables"]
    MART --> BI["Analytics · Tableau use case"]
```

The SQL scripts implement two independent variants:

| Variant | Ingestion | Processing |
| --- | --- | --- |
| Internal stage | Scheduled `COPY INTO` every five minutes | Streams, stored procedures, and dependent tasks |
| Amazon S3 | External stage, storage integration, and Snowpipe with `AUTO_INGEST = TRUE` | Scheduled stream-aware cleaning and a dependent dimensional build task |

The S3 variant requires AWS IAM trust and permissions plus event notification configuration before auto-ingest can function. The analytical dynamic tables specify a one-hour target lag.

## Data model

The source schema represents ten entities: patients, physicians, departments, specialties, rooms, procedure types, appointments, consultations, procedures, and hospitalizations.

The dimensional layer follows Kimball-style modeling.

| Fact table | Grain |
| --- | --- |
| `FACT_CITA` | One appointment |
| `FACT_CONSULTA` | One consultation |
| `FACT_PROCEDIMIENTO` | One procedure |
| `FACT_HOSPITALIZACION` | One hospitalization |

Dimension tables cover dates, patients, physicians, rooms, and procedure types. Physicians include specialty and department attributes. Business entities use surrogate keys; the date dimension uses a numeric date key. Dimension attributes are updated in place using SCD Type 1-style `MERGE` statements. The date dimension supports admission and discharge dates.

## Data quality and transformation

- Preserve source-file metadata and load timestamps in raw tables.
- Apply safe conversions with `TRY_TO_NUMBER`, `TRY_TO_DATE`, `TRY_TO_TIME`, and `TRY_TO_DECIMAL`.
- Normalize text and reject rows without a valid business identifier from the clean-layer merge.
- Deduplicate incoming records by business key using `ROW_NUMBER` and the load timestamp.
- Use `MERGE` to insert or update records in the clean and dimensional layers.
- Trigger clean-layer processing when append-only streams contain data.

## Analytical use cases

The base pipelines define dynamic tables for:

1. Monthly hospitalization activity.
2. Revenue by medical specialty.
3. Appointment effectiveness by physician.
4. Profile of attended patients.
5. Room utilization.

A separate data mart supports a Tableau exercise on medical office rent. It calculates consultation revenue and volume, appointment conversion, cancellations and no-shows, and illustrative rent recommendations. The exercise is a simulated scenario, not a validated financial decision model.

## Repository structure

| File | Purpose |
| --- | --- |
| [hospital_snowflake_pipeline.sql](hospital/scripts/hospital_snowflake_pipeline.sql) | Internal-stage pipeline |
| [hospital_snowflake_pipeline_s3.sql](hospital/scripts/hospital_snowflake_pipeline_s3.sql) | S3 and Snowpipe pipeline |
| [datamart_tableau_renta_consultorios.sql](hospital/scripts/datamart_tableau_renta_consultorios.sql) | Additional analytical data mart |
| [practica_datawarehouse_hospital_snowflake.md](hospital/scripts/practica_datawarehouse_hospital_snowflake.md) | Original teaching exercise (Spanish) |
| [README_practica.md](hospital/scripts/README_practica.md) | Tableau exercise and suggested KPIs (Spanish) |
| `manos_bajio/` | Separate data-preparation exercises; not part of the hospital pipeline |

## Reproducing the project

1. Use a dedicated Snowflake learning environment with permissions to create warehouses, databases, stages, tasks, and dynamic tables.
2. Prepare the ten synthetic CSV files using the schemas described in the SQL scripts and the original practice.
3. Choose one ingestion variant. For S3, replace the environment-specific bucket and IAM role settings and configure storage integration and notifications. For the internal stage, upload the CSVs using a compatible client and the named stage.
4. Review the SQL before running it: the scripts include `CREATE OR REPLACE` statements and can recreate database objects. Run only in an isolated demonstration environment.
5. Load the files and inspect raw and clean records, dimensional tables, and data-mart outputs. Verify task, pipe, and dynamic table status.
6. Optionally run the additional rent data mart after building the S3 variant and use the practice guide to explore its output in Tableau. Suspend unused compute resources after experimentation.

Large generated datasets are intentionally excluded from version control. The dataset-generation script and a small reproducible sample still need to be restored to the portfolio.

## Limitations and next steps

- Publish a working synthetic data generator and a small sample dataset.
- Add automated quality checks, rejected-row auditing, reconciliation tests, and validation of fact-table joins and KPI definitions.
- Add operational monitoring, failure recovery, and cost/performance benchmarks.
- Document verified execution results and attach dashboard evidence.

The repository demonstrates design and implementation artifacts. No measured throughput, production deployment, or verified runtime results are claimed here.
