import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()


def load_data(df):
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT"),
    )

    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute(
            """
            INSERT INTO crypto (id, symbol, name, price, market_cap, volume)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO NOTHING;
            """,
            (
                row["id"],
                row["symbol"],
                row["name"],
                row["price"],
                row["market_cap"],
                row["volume"],
            ),
        )

    conn.commit()
    cur.close()
    conn.close()
