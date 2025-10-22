from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="download_file",
    start_date=datetime(2025, 10, 10),
    schedule_interval=None,
    catchup=False,
    tags=["Download_csv"]
) as dag:
    
    download_houses = BashOperator(
    task_id="download_csv",
    bash_command=(
        'set -euo pipefail; '
        'mkdir -p /opt/airflow/data && '
        'curl -fL --retry 3 --retry-delay 2 '
        '-o /opt/airflow/data/russian_houses.csv '
        '"https://www.dropbox.com/scl/fi/gwntio0nf2n5pwxkohrko/russian_houses.csv?rlkey=1fd46vmyjtlnnyvbgcwgheooz&st=9pfou3jq&dl=1" && '
        'ls -lh /opt/airflow/data/russian_houses.csv'
        ),
    )

    check = BashOperator(
        task_id="check_file",
        bash_command=(
            "set -e; "
            "ls -lh /opt/airflow/data && "
            "wc -l /opt/airflow/data/russian_houses.csv || true && "
            "sha1sum /opt/airflow/data/russian_houses.csv || shasum /opt/airflow/data/russian_houses.csv || true"
        )
    )
    download_houses >> check