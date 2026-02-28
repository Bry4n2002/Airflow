from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import os
import sys

current_dag_dir = os.path.dirname(os.path.abspath(__file__))
project_root_dir = os.path.join(current_dag_dir, '..')
scripts_dir = os.path.join(project_root_dir, 'etl')
data_dir = os.path.join(project_root_dir, 'data')

if scripts_dir not in sys.path:
    sys.path.append(scripts_dir)

from etl import extract_data, transform_data, load_data

INPUT_CSV_PATH = os.path.join(data_dir, 'crypto50_metadata.csv')
OUTPUT_CSV_PATH = os.path.join(data_dir, 'transformed_users_output.csv')

with DAG(
    dag_id='first_simple_etl_dag',
    start_date=datetime(2023, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=['etl', 'tutorial'],
) as dag:

    extract_task = PythonOperator(
        task_id='extract_data',
        python_callable=extract_data,
        op_kwargs={'file_path': INPUT_CSV_PATH},
    )

    transform_task = PythonOperator(
        task_id='transform_data',
        python_callable=transform_data,
        op_kwargs={
            'data_json': "{{ ti.xcom_pull(task_ids='extract_data') }}"
        },
    )

    load_task = PythonOperator(
        task_id='load_transformed_data_to_csv',
        python_callable=load_data,
        op_kwargs={
            'data_json': "{{ ti.xcom_pull(task_ids='transform_data') }}",
            'output_csv_path': OUTPUT_CSV_PATH
        },
    )

    extract_task >> transform_task >> load_task