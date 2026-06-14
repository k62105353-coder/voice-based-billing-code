import sqlite3

def get_price(item):

    conn = sqlite3.connect("products.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT price FROM products WHERE name=?",
        (item,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return None
