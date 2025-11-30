# Airflow Pipeline Lab

이 저장소는 Apache Airflow의 다양한 기능, 특히 TaskFlow API에 초점을 맞춘 예제 DAG들을 포함하고 있습니다.

## 프로젝트 구조

DAG들은 `dags/` 디렉토리에 위치합니다:

*   **`basic_taskflow.py` (DAG ID: `basic_taskflow_v1`)**:
    *   `@dag`와 `@task` 데코레이터를 사용하여 DAG를 정의하는 최소한의 예제입니다.
    *   간단한 "Hello World" 스타일의 태스크를 보여줍니다.

*   **`basic_taskflow_v2.py` (DAG ID: `basic_taskflow_v2`)**:
    *   여러 유사한 DAG가 공존하는 방법을 보여주는 기본 예제의 변형입니다.

*   **`etl_with_error_handling.py` (DAG ID: `etl_with_error_handling`)**:
    *   간단한 ETL(Extract, Transform, Load) 파이프라인을 보여줍니다.
    *   Airflow의 재시도 메커니즘(`retries`, `retry_delay`)을 보여주기 위해 변환 단계에서 시뮬레이션된 임의 에러를 포함합니다.

*   **`etl_with_context.py` (DAG ID: `etl_with_context`)**:
    *   `get_current_context()`를 사용하여 태스크 내에서 Airflow의 런타임 컨텍스트 변수(예: `run_id`, `logical_date`, `task_instance`)에 접근하는 방법을 보여줍니다.

## 사전 요구 사항

*   Python 3.x
*   Apache Airflow 2.x

## 실행 방법

1.  **Airflow 환경 초기화** (아직 수행하지 않은 경우):
    ```bash
    export AIRFLOW_HOME=$(pwd)
    airflow db init
    ```

2.  **사용자 생성**:
    ```bash
    airflow users create \
        --username admin \
        --firstname Admin \
        --lastname User \
        --role Admin \
        --email admin@example.com
    ```

3.  **스케줄러 및 웹서버 시작**:
    ```bash
    airflow scheduler
    # 별도의 터미널에서 실행
    airflow webserver
    ```

4.  **UI 접속**:
    브라우저를 열고 `http://localhost:8080`으로 이동하세요. 위에 나열된 DAG들을 볼 수 있습니다.

## 개발

이 프로젝트는 Python 함수 호출을 사용하여 태스크 간의 의존성 관리를 추상화함으로써 DAG 작성 프로세스를 단순화하는 Airflow TaskFlow API를 사용합니다.
