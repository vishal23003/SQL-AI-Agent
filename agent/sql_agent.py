import logging
import re

from langchain_community.utilities import SQLDatabase

from config import config
from llm.custom_llm import CustomChatLLM
from utils.sql_safety import is_safe_sql, check_for_injection

logger = logging.getLogger(__name__)


class SQLAgentError(Exception):
    pass


def build_agent(db: SQLDatabase):

    llm = CustomChatLLM()

    logger.info("SQL agent initialized")

    return llm


def clean_sql_query(query: str) -> str:

    if not query:
        return ""

    query = query.replace("```sql", "")
    query = query.replace("```", "")

    query = query.strip()

    return query


def generate_nl_explanation_prompt(question: str, sql_query: str, result: str) -> str:

    return f"""
You are a helpful data analyst assistant.

A user asked a question about employee data. A SQL query was run and returned results.
Your job is to answer the user's question in clear, friendly natural language based on the results.

RULES:
- Answer in 1-3 concise sentences
- Use plain English, no SQL or technical jargon
- Be specific: include key numbers, names, or facts from the result
- If the result is empty, say "No records were found matching your query."
- Do NOT repeat the SQL query

USER QUESTION:
{question}

SQL QUERY USED:
{sql_query}

QUERY RESULT (raw data):
{result}

NATURAL LANGUAGE ANSWER:
"""


def generate_sql_prompt(question: str, max_rows: int):

    return f"""
You are an expert PostgreSQL SQL query generator.

Convert the user question into SQL.

STRICT RULES:
- Return ONLY SQL
- No explanation
- No markdown
- No comments
- Use ONLY SELECT queries
- Always use LIMIT {max_rows}

DATABASE:

Table: employees

Columns:
- employee_id
- first_name
- last_name
- department
- designation
- salary
- city
- joining_date
- performance_rating
- projects_completed

USER QUESTION:
{question}

SQL:
"""


def run_query(llm, db, question: str) -> dict:

    response = {
        "question": question,
        "sql": "",
        "result": "",
        "explanation": "",
        "error": None,
    }

    try:

        question = question.strip()

        if not question:

            response["error"] = (
                "Please enter a valid question."
            )

            return response

        if check_for_injection(question):

            response["error"] = (
                "Potential SQL injection detected."
            )

            return response

        logger.info(
            "Running query: %s",
            question
        )

        prompt = generate_sql_prompt(
            question,
            config.MAX_RESULT_ROWS
        )

        sql_response = llm.invoke(prompt)

        sql_query = str(sql_response.content)

        print("=" * 60)
        print("RAW SQL RESPONSE:")
        print(sql_query)
        print("=" * 60)

        sql_query = clean_sql_query(sql_query)

        if not sql_query:

            response["error"] = (
                "LLM returned empty SQL query."
            )

            return response

        # Extract SELECT query only
        sql_match = re.search(
            r"(SELECT\s+.*?;)",
            sql_query,
            re.DOTALL | re.IGNORECASE
        )

        if sql_match:

            sql_query = (
                sql_match.group(1).strip()
            )

        safe, reason = is_safe_sql(
            sql_query,
            allow_write=config.ALLOW_WRITE_OPERATIONS
        )

        if not safe:

            response["error"] = (
                f"Unsafe query blocked: {reason}"
            )

            return response

        logger.info(
            "Executing SQL: %s",
            sql_query
        )

        result = db.run(sql_query)

        response["sql"] = sql_query
        response["result"] = str(result)

        # Generate natural language explanation from the result
        nl_prompt = generate_nl_explanation_prompt(
            question,
            sql_query,
            str(result)
        )

        nl_response = llm.invoke(nl_prompt)
        explanation = str(nl_response.content).strip()

        response["explanation"] = (
            explanation if explanation
            else "Query executed successfully."
        )

        return response

    except Exception as exc:

        logger.exception(
            "Query execution failed"
        )

        response["error"] = str(exc)

        return response