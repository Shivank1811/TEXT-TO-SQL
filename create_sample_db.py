"""
Day 13 AI project: build shop.db, the sample SQLite database for the Text-to-SQL app.

Tables (see day31/text_to_sql_plan.md):
    customers(customer_id, name, city, signup_date)          15 rows
    products(product_id, name, category, price)              10 rows
    orders(order_id, customer_id, product_id, quantity, order_date)   30 rows

Run from this folder:  python create_sample_db.py
Expected output:
    customers: 15 rows
    products: 10 rows
    orders: 30 rows

Sample data is made up. Customer 15 (Kiran) has no orders and product 10 (Desk Lamp)
was never ordered, so LEFT JOIN questions have something to find.
"""
import sqlite3

customers = [
    (1, "Asha", "Delhi", "2026-01-05"),
    (2, "Ravi", "Mumbai", "2026-01-12"),
    (3, "Meena", "Patna", "2026-02-03"),
    (4, "Arjun", "Delhi", "2026-02-18"),
    (5, "Priya", "Bengaluru", "2026-03-01"),
    (6, "Rohit", "Patna", "2026-03-09"),
    (7, "Neha", "Mumbai", "2026-03-22"),
    (8, "Vikram", "Pune", "2026-04-02"),
    (9, "Sneha", "Delhi", "2026-04-15"),
    (10, "Aman", "Ranchi", "2026-05-06"),
    (11, "Pooja", "Bengaluru", "2026-05-20"),
    (12, "Karan", "Pune", "2026-06-11"),
    (13, "Divya", "Patna", "2026-07-01"),
    (14, "Sahil", "Mumbai", "2026-07-19"),
    (15, "Kiran", "Ranchi", "2026-08-08"),
]

products = [
    (1, "Notebook", "Stationery", 60),
    (2, "Pen Pack", "Stationery", 120),
    (3, "Backpack", "Bags", 1499),
    (4, "Water Bottle", "Kitchen", 349),
    (5, "Headphones", "Electronics", 1999),
    (6, "USB Cable", "Electronics", 249),
    (7, "Lunch Box", "Kitchen", 499),
    (8, "Calculator", "Electronics", 899),
    (9, "Laptop Sleeve", "Bags", 799),
    (10, "Desk Lamp", "Electronics", 1299),
]

orders = [
    (1, 1, 1, 3, "2026-09-01"), (2, 1, 5, 1, "2026-09-03"), (3, 2, 2, 2, "2026-09-04"),
    (4, 3, 3, 1, "2026-09-06"), (5, 4, 4, 2, "2026-09-07"), (6, 5, 5, 1, "2026-09-10"),
    (7, 6, 1, 5, "2026-09-12"), (8, 7, 7, 1, "2026-09-15"), (9, 8, 8, 1, "2026-09-18"),
    (10, 9, 6, 3, "2026-09-20"), (11, 2, 9, 1, "2026-09-22"), (12, 3, 2, 4, "2026-09-25"),
    (13, 10, 4, 1, "2026-09-28"), (14, 11, 5, 2, "2026-10-01"), (15, 12, 3, 1, "2026-10-03"),
    (16, 13, 1, 10, "2026-10-05"), (17, 14, 7, 2, "2026-10-08"), (18, 1, 6, 1, "2026-10-10"),
    (19, 4, 8, 1, "2026-10-12"), (20, 5, 9, 1, "2026-10-15"), (21, 6, 2, 3, "2026-10-18"),
    (22, 7, 4, 1, "2026-10-20"), (23, 8, 3, 1, "2026-10-22"), (24, 9, 5, 1, "2026-10-25"),
    (25, 10, 1, 2, "2026-10-28"), (26, 11, 6, 2, "2026-11-01"), (27, 12, 7, 1, "2026-11-04"),
    (28, 13, 9, 1, "2026-11-07"), (29, 14, 8, 1, "2026-11-10"), (30, 3, 4, 2, "2026-11-12"),
]

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

# Start fresh each run, so running the script twice doesn't double the rows.
cur.execute("DROP TABLE IF EXISTS orders")
cur.execute("DROP TABLE IF EXISTS products")
cur.execute("DROP TABLE IF EXISTS customers")

# Done for you, as the example:
cur.execute("CREATE TABLE customers (customer_id INTEGER, name TEXT, city TEXT, signup_date TEXT)")

# Blank 1: products(product_id, name, category, price). Which type is price?
cur.execute("CREATE TABLE products (product_id INTEGER, name TEXT, category TEXT, price REAL)")

# Blank 2: orders(order_id, customer_id, product_id, quantity, order_date)
cur.execute("CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, product_id INTEGER, quantity INTEGER, order_date TEXT)")

cur.executemany("INSERT INTO customers VALUES (?, ?, ?, ?)", customers)
cur.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", products)
# Blank 3: how many ? for orders?
cur.executemany("INSERT INTO orders VALUES (?, ?, ?, ? ,?)", orders)

# Blank 4: save the changes
conn.commit()

for table in ["customers", "products", "orders"]:
    count = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

conn.close()
