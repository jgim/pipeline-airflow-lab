"""
Basic TaskFlow API Example DAG.

This DAG demonstrates a simple usage of the Airflow TaskFlow API
to define a single task workflow.
"""
from datetime import datetime, timedelta
from airflow.decorators import dag, task

# Default arguments for the DAG
DEFAULT_ARGS = {
    "owner": "jgim",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

@dag(
    dag_id="basic_taskflow_v1",
    schedule=timedelta(seconds=10), 
    start_date=datetime(2025, 11, 24),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["example", "taskflow", "basic"],
    doc_md=__doc__,
)
def basic_taskflow_pipeline():
    """
    Defines the basic taskflow pipeline structure.
    """
    
    @task(task_id="print_startup_message")
    def print_hello():
        """
        A simple task that prints a message to the logs.
        """
        print("Basic TaskFlow pipeline is executing.")

    # Invoke the task
    print_hello()

# Instantiate the DAG
dag_instance = basic_taskflow_pipeline()