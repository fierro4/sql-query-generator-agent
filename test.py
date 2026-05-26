from sql_agent.tools import sql_tool

question = "Show top 5 products by price"

response = sql_tool(question)

print(response)