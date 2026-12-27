from google import genai
import sqlite3
def clean_sql(text):
    text = text.replace("```sql", "")
    text = text.replace("```", "")
    return text.strip()
client=genai.Client()
rules= "You are a SQL assistant. Reply with only the SQL query as plain text. No explanation, no markdown, no backticks."
schema = """
customers (customer_id INTEGER, name TEXT, city TEXT, signup_date TEXT)
products  (product_id INTEGER, name TEXT, category TEXT, price REAL)
orders    (order_id INTEGER, customer_id INTEGER, product_id INTEGER, quantity INTEGER, order_date TEXT)
"""

question= "How much money has each customer spent in total?"
prompt = "Tables:\n" + schema + "\nQuestion: " + question

interaction=client.interactions.create(
    model="gemini-3.5-flash-lite",
    input= prompt, 
    system_instruction=rules,
   
)
sql = clean_sql(interaction.output_text)
print(sql)

conn = sqlite3.connect("shop.db")
cur = conn.cursor()
cur.execute(sql)
rows = cur.fetchall()          
for row in rows:
    print(row)      
conn.close()