"""
ETL Pipeline with Error Handling Example.

This DAG demonstrates a simple ETL (Extract, Transform, Load) pipeline
using the TaskFlow API, with a simulated error in the transformation step
to demonstrate retry logic.
"""
import random
from datetime import datetime, timedelta
from typing import Dict, Any
from airflow.decorators import dag, task

# Default arguments for the DAG
DEFAULT_ARGS = {
    "owner": "jgim",
    "retries": 5,
    "retry_delay": timedelta(seconds=3),
}

@dag(
    dag_id="etl_with_error_handling",
    schedule=timedelta(seconds=10),
    start_date=datetime(2025, 11, 24),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["example", "taskflow", "etl", "error-handling"],
    doc_md=__doc__,
)
def etl_error_handling_pipeline():
    """
    Defines the ETL pipeline with error handling.
    """

    @task(task_id="extract_data")
    def extract() -> Dict[str, Any]:
        """
        Simulates data extraction from an API.
        """
        print("Executing extract task...")
        return {"value": 42, "source": "fake_api"}

    @task(task_id="transform_data")
    def transform(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Simulates data transformation with random failure.
        """
        if random.random() < 0.5:
            print("Simulated error occurred!")
            raise Exception("Random simulated error for retry demonstration!")

        print(f"Executing transform task with input: {data}")
        data["value"] = data["value"] * 10
        return data
       
    @task(task_id="load_data")
    def load(data: Dict[str, Any]):
        """
        Simulates loading data to a destination.
        """
        print(f"Executing load task. Final data: {data}")
        
    # Define the workflow
    raw_data = extract()
    transformed_data = transform(raw_data)
    load(transformed_data)

# Instantiate the DAG
dag_instance = etl_error_handling_pipeline()