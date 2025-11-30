# Airflow Pipeline Lab

This repository contains example DAGs demonstrating various features of Apache Airflow, specifically focusing on the TaskFlow API.

## Project Structure

The DAGs are located in the `dags/` directory:

*   **`basic_taskflow.py` (DAG ID: `basic_taskflow_v1`)**:
    *   A minimal example of defining a DAG using the `@dag` and `@task` decorators.
    *   Demonstrates a simple "Hello World" style task.

*   **`basic_taskflow_v2.py` (DAG ID: `basic_taskflow_v2`)**:
    *   A variation of the basic example to show how multiple similar DAGs can coexist.

*   **`etl_with_error_handling.py` (DAG ID: `etl_with_error_handling`)**:
    *   Demonstrates a simple ETL (Extract, Transform, Load) pipeline.
    *   Includes simulated random errors in the transformation step to showcase Airflow's retry mechanism (`retries`, `retry_delay`).

*   **`etl_with_context.py` (DAG ID: `etl_with_context`)**:
    *   Shows how to access Airflow's runtime context variables (e.g., `run_id`, `logical_date`, `task_instance`) within a task using `get_current_context()`.

## Prerequisites

*   Python 3.x
*   Apache Airflow 2.x

## How to Run

1.  **Initialize Airflow Environment** (if not already done):
    ```bash
    export AIRFLOW_HOME=$(pwd)
    airflow db init
    ```

2.  **Create a User**:
    ```bash
    airflow users create \
        --username admin \
        --firstname Admin \
        --lastname User \
        --role Admin \
        --email admin@example.com
    ```

3.  **Start the Scheduler and Webserver**:
    ```bash
    airflow scheduler
    # In a separate terminal
    airflow webserver
    ```

4.  **Access the UI**:
    Open your browser and go to `http://localhost:8080`. You should see the DAGs listed above.

## Development

This project uses the Airflow TaskFlow API which simplifies the DAG writing process by abstracting the dependency management between tasks using Python function calls.
