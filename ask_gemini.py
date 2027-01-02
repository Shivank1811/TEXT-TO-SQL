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
def get_sql(question, use_schema=True):
    if use_schema:
        prompt = "Tables:\n" + schema + "\nQuestion: " + question
    else:
        prompt = question
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        system_instruction=rules,
    )
    return clean_sql(interaction.output_text)


def run_sql(sql):
    if not sql.upper().startswith("SELECT"):
        print("Blocked: only SELECT is allowed")
        return []
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    question = "How much money has each customer spent in total?"
    sql = get_sql(question)
    print(sql)

    rows = run_sql(sql)
    for row in rows:
        print(row)
