import psycopg2
from flask import g

import config


def get_db():
    if "db" not in g:
        g.db = psycopg2.connect(
            host=config.DB_HOST,
            dbname=config.DB_NAME,
            user="bank_app",
            password=config.DB_PASSWORD,
        )
    return g.db
