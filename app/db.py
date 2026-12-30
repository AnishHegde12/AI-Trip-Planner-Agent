import os
import psycopg
from psycopg.rows import dict_row
from langgraph.checkpoint.postgres import PostgresSaver

import app.config


def get_db_url():
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise ValueError("Database URL is missing. Please add the db url in .env file.")

    is_local = "localhost" in db_url or "127.0.0.1" in db_url
    if not is_local and "sslmode" not in db_url:
        separator = "&" if "?" in db_url else "?"
        db_url = f"{db_url}{separator}sslmode=require"
    return db_url


db_url = get_db_url()
__conn = psycopg.connect(
    db_url,
    autocommit=True,
    row_factory=dict_row,
)
checkpointer = PostgresSaver(__conn)
checkpointer.setup()
