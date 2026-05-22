from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="ecommerce_etl_pipeline",
    start_date=datetime(2025, 5, 16),
    catchup=False,
    tags=["ecommerce"],
) as dag:

    generate_data = BashOperator(
        task_id="generate_data",
        bash_command='echo "Generating ecommerce data..."'
    )

    load_postgres = BashOperator(
        task_id="load_postgres",
        bash_command='echo "Loading data into PostgreSQL..."'
    )

    transform_data = BashOperator(
        task_id="transform_data",
        bash_command='echo "Transforming warehouse data..."'
    )

    generate_data >> load_postgres >> transform_data
