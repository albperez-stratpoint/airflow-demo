"""Presentation: minimal DAG with calendar/timetable scheduling (@daily)."""

from __future__ import annotations

import logging

from airflow.decorators import dag, task
from pendulum import datetime as pendulum_datetime

logger = logging.getLogger(__name__)

DAG_ID = "presentation_daily_simple"
START_DATE = pendulum_datetime(2024, 1, 1, tz="UTC")


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule="@daily",
    catchup=False,
    tags=["presentation", "schedule", "daily"],
    doc_md="Runs once per day. Compare with `presentation_cron_schedule` for explicit cron.",
)
def presentation_daily_simple() -> None:
    @task(task_id="ingest_demo")
    def ingest_demo() -> None:
        logger.info("Daily demo: ingest step (check Grid / Run for schedule alignment).")

    @task(task_id="summarize_demo")
    def summarize_demo() -> None:
        logger.info("Daily demo: summarize step.")

    ingest_demo() >> summarize_demo()


presentation_daily_simple()
