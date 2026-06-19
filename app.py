"""
app.py – Streamlit UI for SQL AI Agent
Run:
streamlit run app.py
"""

import pandas as pd
import streamlit as st

from decimal import Decimal
import datetime

from config import config
from db import get_sql_database, get_schema_summary
from agent import build_agent, run_query

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="SQL AI Agent",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# MODERN UI CSS
# ─────────────────────────────────────────────────────────────

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Hide streamlit items */
#MainMenu, footer, header {
    visibility: hidden;
}

/* Main app */
.stApp {
    background-color: #f5f7fb;
}

/* Main container */
.block-container {
    padding-top: 1rem;
    max-width: 95%;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e5e7eb;
}

[data-testid="stSidebar"] * {
    color: #111827 !important;
}

/* Chat input */
.stChatInput textarea {
    background: white !important;
    border: 1px solid #d1d5db !important;
    border-radius: 12px !important;
    color: #111827 !important;
    font-size: 15px !important;
}

.stChatInput textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 1px #6366f1 !important;
}

/* User message */
.user-message {
    background: #4f46e5;
    color: white;
    padding: 12px 16px;
    border-radius: 14px;
    margin-bottom: 10px;
    margin-top: 20px;
    font-size: 15px;
    width: fit-content;
    max-width: 75%;
    margin-left: auto;
}

/* Assistant container */
.assistant-box {
    background: white;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    padding: 18px;
    margin-top: 10px;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}

/* Code block */
pre {
    border-radius: 12px !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    overflow: hidden;
}

/* Headers */
h1, h2, h3 {
    color: #111827;
}

/* Buttons */
.stButton button {
    background: white;
    color: #111827;
    border: 1px solid #d1d5db;
    border-radius: 10px;
}

.stButton button:hover {
    border-color: #6366f1;
    color: #6366f1;
}

/* Metric cards */
.metric-box {
    background: white;
    border: 1px solid #e5e7eb;
    padding: 14px;
    border-radius: 12px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────

st.markdown("""
<div style="
padding:20px;
background:white;
border-bottom:1px solid #e5e7eb;
margin-bottom:20px;
border-radius:12px;
">

<h2 style="
margin:0;
color:#111827;
font-size:28px;
">
⬡ SQL AI Agent
</h2>

<p style="
margin-top:8px;
color:#6b7280;
font-size:14px;
">
Ask questions in natural language and get SQL + results instantly
</p>

</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# DATABASE CONNECTION
# ─────────────────────────────────────────────────────────────

try:

    db = get_sql_database(
        config.DATABASE_URI
    )

except Exception as exc:

    st.error(f"Database connection failed: {exc}")
    st.stop()

# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────

with st.sidebar:

    st.markdown("## Database Status")

    try:

        tables = db.get_usable_table_names()

        st.success("Connected Successfully")

        st.markdown("### Available Tables")

        for table in tables:

            st.markdown(f"""
            <div class="metric-box">
                📄 {table}
            </div>
            """, unsafe_allow_html=True)

        with st.expander("View Full Schema"):

            st.code(
                get_schema_summary(db),
                language="sql"
            )

    except Exception as exc:

        st.error(str(exc))

    st.markdown("---")

    st.markdown("## LLM Configuration")

    st.info(config.LLM_MODEL)

    st.caption(config.LLM_BASE_URL)

# ─────────────────────────────────────────────────────────────
# AGENT INIT
# ─────────────────────────────────────────────────────────────

@st.cache_resource(show_spinner=False)
def get_agent():

    return build_agent(db)

try:

    agent = get_agent()

except Exception as exc:

    st.error(f"Agent setup failed: {exc}")
    st.stop()

# ─────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────

if "history" not in st.session_state:

    st.session_state.history = []

# ─────────────────────────────────────────────────────────────
# EXAMPLE QUESTIONS
# ─────────────────────────────────────────────────────────────

st.markdown("### Example Questions")

col1, col2, col3 = st.columns(3)

examples = [
    "Show all employees",
    "Show top 5 employees",
    "Show employees from Mumbai",
    "Show highest salary",
    "Show Engineering employees",
    "Count total employees"
]

for i, q in enumerate(examples):

    with [col1, col2, col3][i % 3]:

        if st.button(q):

            st.session_state.example_question = q

# ─────────────────────────────────────────────────────────────
# CHAT HISTORY
# ─────────────────────────────────────────────────────────────

for message in st.session_state.history:

    # USER MESSAGE
    if message["role"] == "user":

        st.markdown(f"""
        <div class="user-message">
        {message["content"]}
        </div>
        """, unsafe_allow_html=True)

    # ASSISTANT MESSAGE
    else:

        response = message["content"]

       # st.markdown(
        #    '<div class="assistant-box">',
         #   unsafe_allow_html=True
        #)

        if response.get("error"):

            st.error(response["error"])

        else:

            sql = response.get("sql", "")
            result_data = response.get("result", "")
            explanation = response.get("explanation", "")

            # SHOW NATURAL LANGUAGE ANSWER
            if explanation:
                st.markdown(f"""
                <div style="
                    background:#f0fdf4;
                    border-left:4px solid #22c55e;
                    border-radius:8px;
                    padding:14px 16px;
                    margin-bottom:14px;
                    color:#111827;
                    font-size:15px;
                    line-height:1.6;
                ">
                🤖 <strong>Answer:</strong> {explanation}
                </div>
                """, unsafe_allow_html=True)

            # SHOW SQL
            with st.expander("View SQL Query"):
                st.code(sql, language="sql")

            # SHOW DATA TABLE
            with st.expander("View Data Table", expanded=True):

                try:

                    parsed = result_data

                    if isinstance(result_data, str):

                        parsed = eval(
                            result_data,
                            {
                                "Decimal": Decimal,
                                "datetime": datetime,
                            }
                        )

                    if (
                        isinstance(parsed, list)
                        and len(parsed) > 0
                    ):

                        # EMPLOYEES TABLE COLUMNS
                        if "employees" in sql.lower():

                            columns = [
                                "employee_id",
                                "first_name",
                                "last_name",
                                "department",
                                "designation",
                                "salary",
                                "city",
                                "joining_date",
                                "performance_rating",
                                "projects_completed"
                            ]

                        else:

                            columns = [
                                f"column_{i+1}"
                                for i in range(len(parsed[0]))
                            ]

                        df = pd.DataFrame(
                            parsed,
                            columns=columns
                        )

                        st.dataframe(
                            df,
                            use_container_width=True,
                            hide_index=True
                        )

                    else:

                        st.write(parsed)

                except Exception:

                    st.write(result_data)

       # st.markdown(
        #    '</div>',
         #   unsafe_allow_html=True
        #)

# ─────────────────────────────────────────────────────────────
# CHAT INPUT
# ─────────────────────────────────────────────────────────────

question = st.chat_input(
    "Ask a question about your data..."
)

# Example button question
if "example_question" in st.session_state:

    question = st.session_state.example_question
    del st.session_state.example_question

# RUN QUERY
if question:

    st.session_state.history.append({
        "role": "user",
        "content": question
    })

    with st.spinner("Thinking... generating SQL and natural language answer..."):

        response = run_query(
            agent,
            db,
            question
        )

    st.session_state.history.append({
        "role": "assistant",
        "content": response
    })

    st.rerun()