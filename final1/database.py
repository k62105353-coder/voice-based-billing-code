import sqlite3

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    price INTEGER
)
""")

products = [
    ("rice", 60),
    ("milk", 30),
    ("biscuit", 20),
    ("soap", 40),
    ("sugar", 45)
]

cursor.executemany(
    "INSERT OR IGNORE INTO products(name,price) VALUES(?,?)",
    products
)

conn.commit()
conn.close()

print("Database Ready")