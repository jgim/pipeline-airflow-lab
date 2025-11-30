"""
Basic TaskFlow API Example DAG (Version 2).

This DAG demonstrates a simple usage of the Airflow TaskFlow API
to define a single task workflow, similar to v1 but as a separate example.
"""
from datetime import datetime, timedelta
from airflow.decorators import dag, task

# Default arguments for the DAG
DEFAULT_ARGS = {
    "owner": "jongseok",
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

@dag(
    dag_id="basic_taskflow_v2",
    schedule=timedelta(seconds=10), 
    start_date=datetime(2025, 11, 24),
    catchup=False,
    default_args=DEFAULT_ARGS,
    tags=["example", "taskflow", "basic"],
    doc_md=__doc__,
)
def basic_taskflow_pipeline_v2():
    """
    Defines the basic taskflow pipeline structure (v2).
    """
    
    @task(task_id="print_startup_message_v2")
    def print_hello_v2():
        """
        A simple task that prints a message to the logs.
        """
        print("Basic TaskFlow pipeline v2 is executing.")

    # Invoke the task
    print_hello_v2()

# Instantiate the DAG
dag_instance = basic_taskflow_pipeline_v2()