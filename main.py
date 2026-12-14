import os
import sys
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


def main():
    load_dotenv(Path(__file__).with_name(".env"))
    conn = None

    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
        )
        with conn, conn.cursor() as cursor:
            cursor.execute("SELECT * FROM public.users ORDER BY id;")
            for row in cursor:
                print(row)
    except psycopg2.Error as error:
        print(f"Ошибка PostgreSQL: {error}", file=sys.stderr)
        return 1
    finally:
        if conn is not None:
            conn.close()

    return 0


if __name__ == "__main__":
    sys.exit(main())
