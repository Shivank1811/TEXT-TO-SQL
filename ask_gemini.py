from google import genai
def clean_sql(text):
    text = text.replace("```sql", "")
    text = text.replace("```", "")
    return text.strip()
client=genai.Client()
rules= "You are a SQL assistant. Reply with only the SQL query as plain text. No explanation, no markdown, no backticks."
question="How many customers are from Delhi?"

interaction=client.interactions.create(
    model="gemini-helium",
    input= question, 
    system_instruction=rules,
   
)
print(clean_sql(interaction.output_text))