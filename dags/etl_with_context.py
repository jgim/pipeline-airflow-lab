"""
ETL Pipeline with Context Access Example.

This DAG demonstrates how to access Airflow context variables
(like run_id, logical_date, etc.) within a task using get_current_context.
"""
from datetime import datetime, timedelta
from typing import Dict, Any
from airflow.decorators import dag, task
from airflow.operators.python import get_current_context

# Default arguments for the DAG
DEFAULT_ARGS = {
    "owner": "jgim",
    "retries": 1,
    "retry_delay": timedelta(seconds=10),
}

@dag(
    dag_id="etl_with_context",
    schedule=timedelta(seconds=5),
    start_date=datetime(2025, 11, 24),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["example", "taskflow", "etl", "context"],
    doc_md=__doc__,
)
def etl_context_pipeline():
    """
    Defines the ETL pipeline that uses Airflow context.
    """

    @task(task_id="extract_data")
    def extract() -> Dict[str, Any]:
        """
        Simulates data extraction.
        """
        print("Executing extract task...")
        return {"value": 42, "source": "fake_api"}

    @task(task_id="transform_data")
    def transform(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulates data transformation.
        """
        print(f"Executing transform task with input: {data}")
        data["value"] = data["value"] * 10
        return data
       
    @task(task_id="load_data_with_context")
    def load(data: Dict[str, Any]):
        """
        Simulates loading data and demonstrates accessing Airflow context.
        """
        context = get_current_context()
        run_id = context["run_id"]                    
        logical_date = context["logical_date"]      
        task_instance = context["task_instance"]
        task_id = task_instance.task_id           
        try_number = task_instance.try_number
        
        print(f"Executing load task.")
        print(f"Context Info - Run ID: {run_id}")
        print(f"Context Info - Logical Date: {logical_date}")
        print(f"Context Info - Task ID: {task_id}")
        print(f"Context Info - Try Number: {try_number}")
        print(f"Final Data: {data}")

    # Define the workflow
    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)

# Instantiate the DAG
dag_instance = etl_context_pipeline()       