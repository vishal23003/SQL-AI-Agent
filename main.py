from config import config

from db import get_sql_database

from agent import build_agent, run_query


def main():

    db = get_sql_database(
        config.DATABASE_URI
    )

    agent = build_agent(db)

    print("=" * 60)
    print("SQL AI Agent")
    print("=" * 60)

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:

            break

        result = run_query(agent, db, question)

        if result["error"]:

            print("\nERROR:")
            print(result["error"])

        else:

            print("\nRESULT:")
            print(result["result"])


if __name__ == "__main__":

    main()
