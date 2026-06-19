from sqlalchemy import create_engine, text
from langchain_community.utilities import SQLDatabase


def get_sql_database(uri):

    db = SQLDatabase.from_uri(
        uri,

        # IMPORTANT
        schema="analytics_training",

        # EXCLUDE VECTOR TABLE
        include_tables=[
            "employees",
            "ecommerce_sales"
        ]
    )

    print("=" * 60)
    print("CONNECTED DATABASE:")
    print(uri)

    inspector = db._inspector

    print("ALL SCHEMAS:")
    print(inspector.get_schema_names())

    print()

    print("SCHEMA TABLES:")
    print(
        inspector.get_table_names(
            schema="analytics_training"
        )
    )

    print()

    print("LANGCHAIN TABLES:")
    print(list(db.get_usable_table_names()))

    print("=" * 60)

    return db


def get_schema_summary(db):

    table_names = db.get_usable_table_names()

    summary = []

    for table in table_names:

        try:

            info = db.get_table_info([table])

            summary.append(info)

        except Exception as exc:

            summary.append(str(exc))

    return "\n\n".join(summary)


def test_pgvector_connection(uri):

    try:

        engine = create_engine(uri)

        with engine.connect() as conn:

            conn.execute(text("SELECT 1"))

        return True, "pgvector connection successful"

    except Exception as exc:

        return False, str(exc)