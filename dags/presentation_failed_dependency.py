"""Presentation: intentional failure + downstream dependency for UI and log demos."""

from __future__ import annotations

import logging

from airflow.decorators import dag, task
from pendulum import datetime as pendulum_datetime

logger = logging.getLogger(__name__)

DAG_ID = "presentation_failed_dependency"
START_DATE = pendulum_datetime(2024, 1, 1, tz="UTC")
DEMO_FAILURE_MESSAGE = (
    "Presentation demo: intentional failure — open the task Log tab to inspect the traceback."
)


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule=None,
    catchup=False,
    tags=["presentation", "failure", "troubleshooting"],
    doc_md="**Manual / on-demand.** Run `extract_demo` → `transform_always_fails` → see `load_after_transform` "
    "skip with default `trigger_rule`. Compare Graph vs Grid vs Logs.",
)
def presentation_failed_dependency() -> None:
    @task(task_id="extract_demo")
    def extract_demo() -> str:
        logger.info("Extract succeeded; next task will fail on purpose for the demo.")
        return "rows=42"

    @task(task_id="transform_always_fails")
    def transform_always_fails(_payload: str) -> None:
        logger.error("About to raise a deliberate exception for troubleshooting walkthrough.")
        raise RuntimeError(DEMO_FAILURE_MESSAGE)

    @task(task_id="load_after_transform")
    def load_after_transform(_upstream_result: object) -> None:
        logger.info("This line should not appear when upstream fails (default all_success).")

    extracted = extract_demo()
    transformed = transform_always_fails(extracted)
    load_after_transform(transformed)


presentation_failed_dependency()
