from datetime import datetime
from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="hello_world",
    start_date=datetime(2024, 1, 1),
    schedule="@once",
    catchup=False,
):
    BashOperator(
        task_id="say_hi",
        bash_command="echo 'Hello from Airflow!' && date"
    )
