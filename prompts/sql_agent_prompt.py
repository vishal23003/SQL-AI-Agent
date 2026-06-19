from langchain.prompts import PromptTemplate


def get_system_prompt(max_rows=20):

    template = """
You are an expert PostgreSQL SQL query generator.

Your task:
Convert natural language questions into PostgreSQL SQL queries.

STRICT RULES:
- Return ONLY SQL.
- No explanations.
- No markdown.
- No comments.
- No headings.
- No reasoning.
- No extra text.
- Use ONLY SELECT queries.
- Always use LIMIT {top_k} unless user specifies otherwise.

DATABASE SCHEMA:
{table_info}

USER QUESTION:
{input}

SQL QUERY:
"""

    return PromptTemplate(
        input_variables=[
            "input",
            "top_k",
            "table_info"
        ],
        template=template
    )