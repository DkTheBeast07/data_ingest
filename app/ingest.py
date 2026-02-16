import requests
import psycopg2
import logging
import os

logFolder = "logs"
os.makedirs(logFolder, exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

apiUrl = "https://jsonplaceholder.typicode.com/posts"

def runJob():
    logging.info("Starting ingestion")

    response = requests.get(apiUrl)
    data = response.json()

    conn = psycopg2.connect(
        host="postgres",
        database="appdb",
        user="user",
        password="password"
    )

    cursor = conn.cursor()

    count = 0

    for row in data:
        cursor.execute(
            "insert into posts(id,title,body) values(%s,%s,%s) on conflict do nothing",
            (row["id"], row["title"], row["body"])
        )
        count += 1

    conn.commit()
    cursor.close()
    conn.close()

    logging.info(f"Inserted {count} rows successfully")


if __name__ == "__main__":
    runJob()
