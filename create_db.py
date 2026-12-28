import os
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

db_name = os.getenv("PGDATABASE", "uiya_alumni_db")
db_user = os.getenv("PGUSER", "postgres")
db_password = os.getenv("PGPASSWORD", "")
db_host = os.getenv("PGHOST", "localhost")
db_port = os.getenv("PGPORT", "5432")

try:
    conn = psycopg2.connect(
        dbname="postgres",
        user=db_user,
        password=db_password,
        host=db_host,
        port=db_port,
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM pg_catalog.pg_database WHERE datname = %s", (db_name,))
    exists = cursor.fetchone()
    if not exists:
        cursor.execute(f'CREATE DATABASE "{db_name}"')
        print(f"Database {db_name} created.")
    else:
        print(f"Database {db_name} already exists.")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Failed to check/create db: {e}")
