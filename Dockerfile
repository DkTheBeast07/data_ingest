FROM python:3.11-slim

RUN apt-get update && apt-get install -y cron

WORKDIR /app

COPY app/requirements.txt .
RUN pip install -r requirements.txt

COPY app/ .

RUN mkdir -p /app/logs

COPY app/cronjob /etc/cron.d/job
RUN chmod 0644 /etc/cron.d/job
RUN crontab /etc/cron.d/job

CMD ["cron", "-f"]
