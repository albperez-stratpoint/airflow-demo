"""Presentation: same idea as daily scheduling but with an explicit cron expression."""

from __future__ import annotations

import logging

from airflow.decorators import dag, task
from pendulum import datetime as pendulum_datetime

logger = logging.getLogger(__name__)

DAG_ID = "presentation_cron_schedule"
START_DATE = pendulum_datetime(2024, 1, 1, tz="UTC")
# Weekdays at 08:00 UTC — adjust for your slide narrative.
CRON_WEEKDAYS_8AM_UTC = "0 8 * * 1-5"


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule=CRON_WEEKDAYS_8AM_UTC,
    catchup=False,
    tags=["presentation", "schedule", "cron"],
    doc_md=f"Cron: `{CRON_WEEKDAYS_8AM_UTC}` — show **DAG Details** for next run / timetable.",
)
def presentation_cron_schedule() -> None:
    @task(task_id="business_hours_job")
    def business_hours_job() -> None:
        logger.info("Cron demo: this DAG is tied to a 5-field cron string, not a preset macro.")

    business_hours_job()


presentation_cron_schedule()
