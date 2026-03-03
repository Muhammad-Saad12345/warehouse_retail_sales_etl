from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

# ---------------- DAG CONFIG ----------------
default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "retries": 1,
}

with DAG(
    dag_id="warehouse_retail_sales_etl",
    default_args=default_args,
    start_date=datetime(2026, 1, 26),
    schedule=None,          
    catchup=False,
    tags=["etl", "retail", "sqlserver"],
) as dag:

    extract = BashOperator(
        task_id="extract_data",
        bash_command="D:\Data Engineer Projects\Basic Projects Foundation\warehouse_retail_sales_etl\extract.py",
    )

    transform = BashOperator(
        task_id="transform_data",
        bash_command="D:\Data Engineer Projects\Basic Projects Foundation\warehouse_retail_sales_etl\transform.py",
    )

    load = BashOperator(
        task_id="load_data",
        bash_command="D:\Data Engineer Projects\Basic Projects Foundation\warehouse_retail_sales_etl\load.py",
    )

    extract >> transform >> load
