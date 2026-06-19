# SQL AI Agent

An AI-powered SQL Assistant that converts natural language questions into SQL queries using a Large Language Model (LLM), executes them on a database, and returns accurate, user-friendly results.

## Features

- Convert natural language to SQL
- Execute SQL queries on the connected database
- AI-powered query generation using an LLM
- Modular project structure
- Prompt engineering for SQL generation
- Error handling and validation
- Easy configuration

## Project Structure

```
SQL-AI-Agent/
│── agent/          # AI agent logic
│── db/             # Database connection and execution
│── llm/            # LLM integration
│── prompts/        # Prompt templates
│── utils/          # Helper functions
│── app.py          # Application entry point
│── main.py         # Main execution script
│── config.py       # Configuration settings
│── requirements.txt
│── README.md
```

## Technologies Used

- Python
- SQL
- OpenAI / LLM
- Git & GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/vishal23003/SQL-AI-Agent.git
```

Move into the project directory:

```bash
cd SQL-AI-Agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

or

```bash
python app.py
```

## Future Enhancements

- Support multiple databases
- Query optimization
- Chat interface
- Conversation memory
- Data visualization
- Authentication and authorization

## Author

**Vishal Wagh**

GitHub: https://github.com/vishal23003