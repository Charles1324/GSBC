import mysql.connector
from mysql.connector import Error, InterfaceError

import environ
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
environ.Env.read_env(env_file=str(BASE_DIR / "scripts" / ".env"))


cur = None
conn = None

try:
    conn = mysql.connector.connect(
        host = env("HOST"),
        user = env("USER"),
        password = env("PASSWORD"),
        database = env("DATABASE"),
        port = env("PORT")
    )

    cur = conn.cursor(buffered=True)

except Exception as e:
    print(f"Error connecting to MySQL: {e}", flush=True)
    conn = None

QUERY_SELECT_PO = """
SELECT po.* 
FROM purchase_order po
JOIN state s ON po.state_fk = s.state_id
WHERE s.is_cancel_order != 1 
AND s.is_finish_order != 1;
"""

QUERY_ADD = """
INSERT INTO notifications (user_fk, order_fk, message, is_read, created_at) VALUES (%s, %s, %s, %s, %s);
"""

MESSAGE = "La date limite de la commande de {} approche."

try:
    cur.execute(QUERY_SELECT_PO)

    purchase_orders = cur.fetchall()
    purchase_orders_to_alert = []

    actual_date = datetime.now().date()

    for order in purchase_orders:
        test = order[6] - actual_date
        if order[6] <= actual_date:
            print(order[17])
            print(order)
            # cur.execute(QUERY_ADD, (order[17], order[0], "", 0, datetime.now()))
            break

    conn.commit()
except Error as e:
    print(f"Error: {e}", flush=True)
finally:
    cur.close()
    conn.close()