"""Presentation: producer DAG that marks a Dataset (asset) as updated."""

from __future__ import annotations

import logging

from airflow.datasets import Dataset
from airflow.decorators import dag, task
from pendulum import datetime as pendulum_datetime

logger = logging.getLogger(__name__)

DAG_ID = "presentation_dataset_producer"
START_DATE = pendulum_datetime(2024, 1, 1, tz="UTC")
# URI must match the consumer DAG exactly.
PRESENTATION_SALES_DATASET_URI = "file://presentation-demo/sales_snapshot"


@dag(
    dag_id=DAG_ID,
    start_date=START_DATE,
    schedule="@daily",
    catchup=False,
    tags=["presentation", "dataset", "producer"],
    doc_md="**Outlets:** updates the Dataset so the consumer can be triggered by data availability.",
)
def presentation_dataset_producer() -> None:
    @task(
        task_id="build_sales_snapshot",
        outlets=[Dataset(PRESENTATION_SALES_DATASET_URI)],
    )
    def build_sales_snapshot() -> None:
        logger.info("Producer: snapshot built; Dataset %s is now updated.", PRESENTATION_SALES_DATASET_URI)

    build_sales_snapshot()


presentation_dataset_producer()
