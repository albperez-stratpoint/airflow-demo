# Airflow demo (2.8.4)

Local Airflow via Docker Compose. Presentation DAGs live in `dags/`.

## Run from scratch (official Compose file)

1. Download the Airflow **2.8.4** Compose file:

   ```bash
   mkdir airflow-demo && cd airflow-demo
   curl -LfO 'https://airflow.apache.org/docs/apache-airflow/2.8.4/docker-compose.yaml'
   ```

2. On **Linux**, set your user id so files in `./dags` and `./logs` are not owned by root:

   ```bash
   echo "AIRFLOW_UID=$(id -u)" > .env
   ```

   On macOS you can often skip this; if you hit permission issues, see the [Airflow Docker Compose guide](https://airflow.apache.org/docs/apache-airflow/2.8.4/howto/docker-compose/index.html).

3. Start the stack (init runs as part of this):

   ```bash
   docker compose up -d
   ```

4. Open **http://localhost:8080** and sign in with **airflow** / **airflow** (defaults from the official file).

## Run this repository

From the repo root (bundled `docker-compose.yaml`, `dags/`, **example DAGs disabled**):

```bash
echo "AIRFLOW_UID=$(id -u)" > .env   # Linux only, if you use local volumes
docker compose up -d
```

Then open **http://localhost:8080** (same default login). Unpause the DAGs you want in the UI.

## Stop

```bash
docker compose down
```

To also remove the database volume: `docker compose down --volumes`.
