# Data Ingestion Pipeline

## Features
- Python API ingestion
- PostgreSQL 16
- Cron job every 5 minutes
- Dockerized
- Volume persistence
- Logging enabled

## Run

docker compose up --build

## Check logs

tail -f app/logs/cron.log

## Connect DB

docker exec -it postgres16 psql -U user -d appdb
