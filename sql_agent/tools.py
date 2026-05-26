import sqlite3
import os

from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")
DB_FILE = "ecommerce.db"




def sql_tool(sql: str):
    """Executes a SQL query against the SQLite database and returns the result.
    Only SELECT queries are allowed."""
    try:

        print("Generated SQL:", sql)

        if not sql.lower().startswith("select"):
            return "ERROR: Only SELECT queries allowed"

        conn = sqlite3.connect(DB_FILE)

        cursor = conn.cursor()

        result = cursor.execute(sql).fetchall()

        conn.close()

        return {
            "sql": sql,
            "result": result
        }

    except Exception as e:
        return f"ERROR: {str(e)}"