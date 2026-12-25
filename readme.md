# Text-to-SQL

Ask a question about a shop's data in plain English and get the SQL query that answers it. The app sends your question to Google Gemini, which returns a clean, runnable SQL query for a small SQLite sales database.

> Work in progress. Next steps: put the database schema in the prompt, run the generated SQL on the database, and show the results in a Streamlit app.

## Example

```
Question: How many customers are from Delhi?
SQL:      SELECT COUNT(*) FROM customers WHERE city = 'Delhi';
```

## Files

| File | What it does |
|---|---|
| `create_sample_db.py` | Builds `shop.db`, a sample SQLite database with 3 tables: `customers`, `products`, `orders` (55 rows of made-up data) |
| `ask_gemini.py` | Sends a question to Gemini with a system prompt that asks for plain SQL only, then cleans the reply |
| `shop.db` | The sample database |

## How to run

```powershell
pip install -r requirements.txt
$env:GEMINI_API_KEY = "your-key-here"   # keep the key out of the code
python create_sample_db.py
python ask_gemini.py
```

## Built with

Python, Google Gemini API (`google-genai`), SQLite
