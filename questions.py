from google import genai
import sqlite3
def clean_sql(text):
    text = text.replace("```sql", "")
    text = text.replace("```", "")
    return text.strip()
client=genai.Client()
rules= "You are a SQL assistant. Reply with only the SQL query as plain text. No explanation, no markdown, no backticks. When a question asks about each customer, use a LEFT JOIN starting from customers, so customers with no orders are included with a total of 0.In GROUP BY, use only what the question asks for: for each category, GROUP BY category only."
schema = """
customers (customer_id INTEGER, name TEXT, city TEXT, signup_date TEXT)
products  (product_id INTEGER, name TEXT, category TEXT, price REAL)
orders    (order_id INTEGER, customer_id INTEGER, product_id INTEGER, quantity INTEGER, order_date TEXT)
"""
questions = [
    "How many customers are from Delhi?",
    "How much money has each customer spent in total?",
    "Which product was never ordered?",
    "Which customers have never placed an order?",
    "What are the top 3 products by total revenue?",
    "How many orders were placed in October 2026?",
    "What is the total revenue for each category?",
    "What is the average order value?",
    "Which month had the highest revenue?",
    "Which customers bought Headphones but not a USB Cable?",
]

conn = sqlite3.connect("shop.db")     
cur = conn.cursor()

for question in questions:
    prompt = "Tables:\n" + schema + "\nQuestion: " + question
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        system_instruction=rules,
    )
    sql = clean_sql(interaction.output_text)
    print("Q:", question)
    print(sql)
    try:
        cur.execute(sql)
        for row in cur.fetchall():
            print(row)
    except sqlite3.Error as e:
        print("FAILED:", e)

conn.close()                         