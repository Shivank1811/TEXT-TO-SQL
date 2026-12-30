import sqlite3
from ask_gemini import get_sql, run_sql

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

for question in questions:
    print("Q:", question)
    sql = get_sql(question)
    print(sql)
    try:
        for row in run_sql(sql):
            print(row)
    except sqlite3.Error as e:
        print("FAILED:", e)
