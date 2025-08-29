# dags/users_etl.py
from datetime import datetime
from pathlib import Path
import os
import csv
import requests

from airflow import DAG
from airflow.decorators import task


with DAG(
    dag_id="users_etl",
    start_date=datetime(2025, 1, 1),
    schedule_interval=None,      
    catchup=False,
    tags=["etl"],
) as dag:

    @task()
    def extract():
        url = "https://jsonplaceholder.typicode.com/users"
        r = requests.get(url)
        r.raise_for_status()
        return r.json()  

    @task()
    def transform(users: list[dict]):
        return [{"id": u["id"], "name": u["name"], "email": u["email"]} for u in users]

    FIELDS = ("id", "name", "email")
    
    @task()
    def load(rows: list[dict], output_dir: str = "/opt/airflow/output", filename: str = "users.csv") -> str:
        out_file = Path(output_dir) / filename
        out_file.parent.mkdir(parents=True, exist_ok=True)
        with out_file.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        return str(out_file)

    load(transform(extract()))
