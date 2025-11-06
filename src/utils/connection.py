import os

import psycopg2


def ps_connection():
    """
    Create a connection to the PostgreSQL Control-database by psycopg2
    :return:
    """
    HOST = os.getenv('DATABASE_HOST')
    PORT = os.getenv('DATABASE_PORT')
    DATABASE = os.getenv('DATABASE_NAME')
    USERNAME = os.getenv('DATABASE_USER')
    PASSWORD = os.getenv('DATABASE_PASSWORD')

    return psycopg2.connect(
        database=DATABASE,
        user=USERNAME,
        password=PASSWORD,
        host=HOST,
        port=PORT
    )
