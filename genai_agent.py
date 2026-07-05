import sqlite3
from google import genai

# 1. Configure the AI setup with the modern SDK
# IMPORTANT: Paste your actual Google AI Studio API key inside the quotes below
API_KEY = "YOUR_API_KEY_HERE"
client = genai.Client(api_key=API_KEY)

# 2. Agent Skill 1: Translate English to SQL
def text_to_sql(user_question):
    prompt = f"""
    You are an expert SQL Data Analyst.
    We have a SQLite database table named 'sales' with the following schema:
    - transaction_id (INTEGER) PRIMARY KEY
    - date (TEXT)
    - product_category (TEXT)
    - region (TEXT)
    - units_sold (INTEGER)
    - revenue (REAL)

    Translate the user's question into a valid SQL SELECT query.
    IMPORTANT: Return ONLY the raw SQL code. Do not include markdown formatting like ```sql or any explanations.
    
    User Question: {user_question}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    
    # Clean up the output in case the AI adds markdown ticks anyway
    clean_query = response.text.replace('```sql', '').replace('```', '').strip()
    return clean_query

# 3. Agent Skill 2: Execute SQL against the database
def execute_sql(sql_query):
    try:
        conn = sqlite3.connect('sales_data.db')
        cursor = conn.cursor()
        cursor.execute(sql_query)
        results = cursor.fetchall()
        conn.close()
        return results
    except Exception as e:
        return f"Database Error: {e}"

# 4. Agent Skill 3: Translate Data back to English
def summarize_results(user_question, sql_query, data_results):
    prompt = f"""
    You are a professional Business Intelligence AI.
    A business user asked this question: "{user_question}"
    To answer it, we ran this SQL query: {sql_query}
    The database returned this raw data: {data_results}

    Provide a concise, professional, and human-readable summary to answer the user's question based ONLY on the data provided.
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )
    return response.text.strip()

# --- THE MAIN INTERFACE ---
if __name__ == "__main__":
    print("🤖 Welcome to the Modern GenAI BI Agent!")
    print("Type 'exit' to quit.\n")
    
    while True:
        # Get user input
        question = input("🧑‍💼 Ask a question about your sales data: ")
        
        if question.lower() == 'exit':
            print("Goodbye!")
            break
            
        print("\n🧠 Agent is thinking...")
        
        # Step 1: English -> SQL
        sql = text_to_sql(question)
        print(f"   [Step 1] Generated SQL: {sql}")
        
        # Step 2: Run SQL against SQLite
        data = execute_sql(sql)
        print(f"   [Step 2] Raw Database Results: {data}")
        
        # Step 3: Raw Data -> English Summary
        print("   [Step 3] Summarizing for the user...")
        final_answer = summarize_results(question, sql, data)
        
        print("\n📊 Final Answer:")
        print("-" * 50)
        print(final_answer)
        print("-" * 50 + "\n")