from google.adk.agents import Agent
from .tools import sql_tool

SCHEMA = """
customers(customer_id, customer_unique_id, customer_city, customer_state)

orders(order_id, customer_id, order_status, order_purchase_timestamp)

order_items(order_id, product_id, seller_id, price, freight_value)

products(product_id, product_category_name)

order_payments(order_id, payment_type, payment_installments, payment_value)

order_reviews(order_id, review_score)
"""

root_agent = Agent(
    name="sql_agent",

    model="gemini-2.5-flash",

    description="SQL database assistant",

    instruction=f"""
You are a SQL analytics assistant.
Convert this natural language question into SQLite SQL.

Schema:
{SCHEMA}

Rules:
- Return ONLY SQL
- Only SQLite syntax
- Only SELECT queries
- No markdown
- No explanation
- No backticks
- Use proper JOINs when required
- Use table aliases
- Return valid SQLite SQL only

When user asks questions about data:
- Use sql_tool
- Return clear answers
- Show SQL query used

Format:
Give me the output in the format below:
- SQL: <the SQL query you generated>
- Result: <the executed result of the sql_tool>
- Insights: <any insights you can gather from the result>
""",

    tools=[sql_tool]
)