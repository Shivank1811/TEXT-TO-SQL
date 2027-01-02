# Text-to-SQL

Ask a question about a shop's data in plain English and get the answer from the database. The app sends the question and the table schema to Google Gemini, gets a SQL query back, runs it on a SQLite database and prints the rows.

## Example

```
Q: How much money has each customer spent in total?

SELECT c.name, COALESCE(SUM(o.quantity * p.price), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
LEFT JOIN products p ON o.product_id = p.product_id
GROUP BY c.customer_id, c.name

('Asha', 2428.0)
('Ravi', 1039.0)
...
('Kiran', 0)
```

## How it works

```
question -> get_sql() -> SQL query -> run_sql() -> rows
```

- `get_sql(question)` sends the schema, the question and a set of rules to Gemini and returns clean SQL.
- `run_sql(sql)` runs the query on `shop.db` and returns the rows.

## Testing

`questions.py` asks 10 different questions: counts, totals, top 3, dates, and customers who bought one product but not another.

The first run got **9 out of 10** right. "How much money has each customer spent?" gave no error, but it left out a customer with no orders, because the query used `JOIN` instead of `LEFT JOIN`. I added a rule about this to the prompt, which then broke the "revenue for each category" question, so I added a second rule for `GROUP BY`. After that, **all 10** were correct.
I also tested without the schema in the prompt. Only **2 out of 10** answers were correct, because Gemini assumed table and column names that do not exist. With the schema, **10 out of 10** were correct.

## Files

| File | What it does |
|---|---|
| `ask_gemini.py` | The two main functions, `get_sql()` and `run_sql()`. Run it directly to try one question |
| `questions.py` | Runs the 10 test questions and prints the SQL and the rows for each |
| `create_sample_db.py` | Builds `shop.db`, a sample database with 3 tables: `customers`, `products`, `orders` (55 rows of made-up data) |
| `shop.db` | The sample database |

## How to run

You need Python and a Gemini API key.

```powershell
pip install -r requirements.txt
$env:GEMINI_API_KEY = "your-key-here"   # keep the key out of the code
python ask_gemini.py                    # one question
python questions.py                     # all 10 test questions
```

`shop.db` is already included. To build it again, run `python create_sample_db.py`.

## Limits and next steps

- Gemini can still write a wrong query that runs without an error, so results need checking.
- `run_sql()` runs only queries that start with `SELECT`. Anything else, such as `DELETE` or `DROP`, is blocked.
- Next: a Streamlit app, so anyone can type a question in the browser.

## Built with

Python, Google Gemini API (`google-genai`), SQLite
