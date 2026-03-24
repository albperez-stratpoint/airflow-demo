"""Presentation: consumer DAG triggered when the producer updates a Dataset."""

from __future__ import annotations

import logging

from airflow.datasets import Dataset
from airflow.decorators import dag, task
from pendulum import datetime as pendulum_datetime

logger = logging.getLogger(__name__)

DAG_ID = "presentation_dataset_consumer"
START_DATE = pendulum_datetime(2024, 1, 1, tz="UTC")
PRESENTATION_SALES_DATASET_URI = "file://presentation-demo/sales_snapshot"


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule=[Dataset(PRESENTATION_SALES_DATASET_URI)],
    catchup=False,
    tags=["presentation", "dataset", "consumer"],
    doc_md="**Schedule:** data-driven. Unpause producer + consumer; run producer to see consumer trigger.",
)
def presentation_dataset_consumer() -> None:
    @task(task_id="consume_sales_snapshot")
    def consume_sales_snapshot() -> None:
        logger.info("Consumer: reacting to Dataset %s (run type: dataset-triggered).", PRESENTATION_SALES_DATASET_URI)

    consume_sales_snapshot()


presentation_dataset_consumer()
