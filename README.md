# AI Agent Course Project

A Python-based AI agent built with **FastAPI**. The agent uses an LLM to
understand user requests, select relevant skills, call registered tools
when needed, and maintain conversation history in a MySQL database.

## About This Project

This project was developed while following the [AI Agent Development Course](https://www.youtube.com/watch?v=m7FygoQeVec&list=PLdYRjtcmHo-E&index=1) by **Amr Lotfy**.

The instructor demonstrates the implementation using Node.js and NestJS. I chose to implement the project using Python and FastAPI, adapting the concepts and architecture explained throughout the course to a different technology stack.

Code comments are also included based on the instructor's explanations to document the concepts and implementation.

## Features

-   **FastAPI API** for receiving chat requests.
-   **LLM integration** through the OpenAI Python SDK, configured to use
    the Groq API.
-   **Agent loop** that allows the model to request tools and use their
    results before producing a final response.
-   **Tool registry** for registering and executing tools. The current
    project includes ticket and user lookup tools.
-   **Skill registry** for providing task-specific instructions to the
    agent. The project includes ticket-related skills.
-   **Conversation memory** stored in MySQL.
-   **Context limit** that sends only a recent portion of the
    conversation history to the LLM.
-   **Database migrations** managed with Alembic.
## Technology Stack

| Area                  | Technology         |
|-----------------------|--------------------|
| Language              | Python             |
| API Framework         | FastAPI            |
| LLM Client            | OpenAI Python SDK  |
| LLM Provider          | Groq               |
| Database              | MySQL              |
| ORM                   | SQLAlchemy         |
| Database Migrations   | Alembic            |
| ASGI Server           | Uvicorn            |

## Project Structure

``` text
ai-agent-course/
├── agent/
│   ├── agent_controller.py
│   ├── agent_service.py
│   └── agent_instructions.py
├── database/
│   ├── database_service.py
│   └── models.py
├── llm/
│   └── llm_service.py
├── memory/
│   └── memory_service.py
├── skills/
│   ├── skill_registry_service.py
│   ├── ticket_overview_skill.py
│   └── ...
├── tools/
│   └── tool_registry_service.py
├── migrations/
│   └── versions/
├── config.py
├── main.py
├── alembic.ini
└── requirements.txt
```

The tree shows the main project areas. Individual files may differ as
the project evolves.

## How the Agent Works

At a high level, a chat request follows this flow:

1.  The API receives the user's message and a `session_id`.
2.  The agent retrieves the conversation history associated with that
    session.
3.  It limits the history sent to the LLM to the most recent context
    items.
4.  The skill registry provides skill definitions, and the LLM selects a
    relevant skill.
5.  The agent combines the general agent instructions with the selected
    skill instructions.
6.  The LLM generates a response. If it requests a tool, the agent
    executes that tool through the tool registry and sends the result
    back to the LLM.
7.  The agent repeats this process up to the configured maximum number
    of iterations.
8.  When the LLM returns a final response, the new conversation items
    are saved to MySQL.

### Agent loop

The agent currently uses a maximum of **5 iterations** per request. The
conversation context limit is currently set to **20 history items**.
These are configurable values in `agent_service.py`.

> The context limit counts history items, not tokens. One conversation
> turn may contain multiple items, such as a user message, assistant
> output, and tool-call results.

## Conversation Memory

Conversation data is stored in MySQL using SQLAlchemy models.

The main tables are:

-   `conversations`: stores each conversation's `session_id`.
-   `conversation_messages`: stores the serialized conversation items
    and links them to a conversation.
-   `alembic_version`: tracks the database migration revision applied by
    Alembic.

The memory service retrieves messages in order and saves new
conversation items. SDK response objects are converted to
JSON-compatible dictionaries before they are stored in the JSON column.

## Configuration

The application reads configuration from environment variables using
`python-dotenv`.

Create a `.env` file in the project root and provide the values required
by your local configuration:

``` env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=your_openai_model

GROQ_API_KEY=your_groq_api_key
GROQ_API_MODEL=your_groq_model
GROQ_API_URL=your_groq_api_url
```

The database settings are currently defined in `config.py`:

-   `DB_HOST`
-   `DB_PORT`
-   `DB_NAME`
-   `DB_USER`
-   `DB_PASSWORD`

Update these values for your local MySQL setup. Do not commit `.env`
files, API keys, or database passwords to source control. Add `.env` to
`.gitignore`.

## Setup

### 1. Clone the repository

``` bash
git clone <your-repository-url>
cd ai-agent-course
```

### 2. Create and activate a virtual environment

``` bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

If you have not yet generated `requirements.txt`, install the project's
dependencies and create it with:

``` bash
pip freeze > requirements.txt
```

### 4. Configure environment variables and MySQL

Create your `.env` file and configure the database values in
`config.py`. Make sure the MySQL server is running and that the
configured database and user exist.

### 5. Apply database migrations

From the project root, run:

``` bash
alembic upgrade head
```

Alembic creates or updates the database tables based on the migration
files in `migrations/versions/`.

### 6. Run the API

``` bash
uvicorn main:app --reload
```

The development server will normally be available at:

``` text
http://127.0.0.1:8000
```

FastAPI's interactive API documentation is normally available at:

``` text
http://127.0.0.1:8000/docs
```

## Database Migrations

When you change or add SQLAlchemy models:

1.  Generate a migration:

    ``` bash
    alembic revision --autogenerate -m "describe your changes"
    ```

2.  Review the generated file in `migrations/versions/`.

3.  Apply the migration:

    ``` bash
    alembic upgrade head
    ```

Autogenerated migrations should always be reviewed before applying them.

## Example Chat Request

The agent endpoint is exposed through the chat controller. The request
uses a message and a session ID. For example, if your controller is
mounted at `/agent/chat`:

``` http
POST /agent/chat
Content-Type: application/json
```

``` json
{
  "message": "Show me the details of ticket 123",
  "session_id": "conversation-123"
}
```

Use the actual route and request schema defined in
`agent/agent_controller.py` if they differ.

## Security Notes

-   Keep API keys and database credentials out of Git.
-   Use environment variables for secrets.
-   Do not expose internal reasoning or sensitive tool output to API
    clients.
-   Validate tool arguments and restrict tools to the operations the
    agent is allowed to perform.

## Current Scope

This README describes the project based on its current implementation: a
FastAPI agent with LLM-driven skill selection, registered tools,
iterative tool execution, and MySQL-backed conversation history. Update
this document as additional tools, skills, endpoints, or deployment
configuration are added.
