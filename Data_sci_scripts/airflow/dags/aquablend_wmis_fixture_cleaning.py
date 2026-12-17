"""Clean a synthetic WMIS fixture and load it into the Supabase test table."""

import pendulum

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import DAG

AIRFLOW_PROJECT_DIR = "/opt/airflow/project/airflow"
DATA_SCI_DIR = "/opt/airflow/project/Data_sci_scripts"

FIXTURE_CSV = f"{AIRFLOW_PROJECT_DIR}/fixtures/wmis_fixture.csv"
CLEANED_CSV = f"{AIRFLOW_PROJECT_DIR}/data/processed/wmis_fixture_cleaned_run.csv"
CLEANING_WRAPPER = f"{AIRFLOW_PROJECT_DIR}/scripts/run_wmis_cleaning.py"
CLEANING_SCRIPT = f"{DATA_SCI_DIR}/clean_wmis_batch1_standalone.py"
UPSERT_SCRIPT = f"{DATA_SCI_DIR}/supabase_final_data_upsert.py"

with DAG(
    dag_id="aquablend_wmis_fixture_cleaning",
    description="Clean WMIS fixture and load into Supabase test table",
    start_date=pendulum.datetime(2026, 9, 1, tz="Australia/Melbourne"),
    schedule=None,
    catchup=False,
    tags=["aquablend", "wmis", "fixture", "test"],
) as dag:

    prepare_output_directory = BashOperator(
        task_id="prepare_output_directory",
        bash_command=f"mkdir -p {AIRFLOW_PROJECT_DIR}/data/processed",
    )

    clean_fixture = BashOperator(
        task_id="clean_fixture",
        bash_command=(
            f"python {CLEANING_WRAPPER} "
            f"--cleaner {CLEANING_SCRIPT} "
            f"--input {FIXTURE_CSV} "
            f"--output {CLEANED_CSV}"
        ),
    )

    load_fixture_to_supabase_test = BashOperator(
        task_id="load_fixture_to_supabase_test",
        bash_command=(
            f"python {UPSERT_SCRIPT} "
            f"{CLEANED_CSV} "
            "--table Final_Data_Airflow_Test"
        ),
    )

    prepare_output_directory >> clean_fixture >> load_fixture_to_supabase_test
