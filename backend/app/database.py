import os
import psycopg


def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "database"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "infrastructure_db"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD")
    )
