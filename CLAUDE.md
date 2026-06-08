# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# On Chinese Windows, pip install -e . can fail with GBK decode errors
# in .pth files. Use PYTHONPATH instead:
export PYTHONPATH="$(pwd)"

# Start stdio mode (for Claude Code / MCP client integration)
python -m app.main

# Start HTTP mode with status page at / (remote access)
python -m app.main --http --port 8100

# Run evaluation suite (30 test cases)
pytest tests/eval_suite.py -v

# Run a single test class
pytest tests/eval_suite.py::TestCalculator -v

# Run with MCP Inspector (dev tool with web UI)
mcp dev app/main.py

# Clear calendar data
rm -f calendar.db test_calendar.db
```

`pip install -e .` works on most systems but on Chinese Windows the generated `_editable_impl_mcp_agent.pth` contains Chinese path bytes that `site.py` reads as GBK, causing `UnicodeDecodeError`. Delete the `.pth` file and use `PYTHONPATH` as shown above.

Requires `.env` with LangFuse credentials (optional). Copy from `.env.example`. LangFuse is optional — tracing is silently disabled if keys are missing.

### Storage on disk

- `calendar.db` — SQLite database (auto-created on first startup), table: `calendar_events`

## Architecture

MCP Server with 4 tools (6 endpoints: get_weather, search_news, add_event, list_events, delete_event, calculate) built on FastMCP high-level API. 2 MCP resources expose server metadata.

```
Transport Layer   MCP SDK: stdio / streamable-http / sse
       ↓
Server Layer      app/server.py — FastMCP + @mcp.tool() + @mcp.resource()
       ↓
Tool Layer        app/tools/*.py — pure functions, zero MCP dependency
       ↓
Data Layer        app/db/database.py — SQLAlchemy async + aiosqlite (calendar only)
Cross-cutting     app/tracing/setup.py — LangFuse @observe (optional)
```

### Entry point (`app/main.py`)

Parses `--http`, `--sse`, `--port`, `--host` CLI flags. Calls `init_db()` then branches:

- **stdio / SSE**: delegates to `mcp.run(transport=...)` (MCP SDK handles everything)
- **streamable-http**: calls `mcp.streamable_http_app()` to get the Starlette ASGI app, inserts a `Route("/", homepage)` for the browser status page, then runs `uvicorn.run(app, ...)` directly. This is the only transport that supports custom HTTP routes alongside the MCP endpoint.

### Server (`app/server.py`)

`create_server(host, port)` returns a `FastMCP("mcp-agent", host=host, port=port)` instance. Registers 6 tools (3 calendar CRUD + weather + news + calculator) and 2 resources (`server://info`, `server://tools`). Each tool applies `@observe()` from LangFuse (no-op if not configured) inside `@mcp.tool()`. Also exports `STATUS_PAGE` — an inline HTML string for the browser homepage at `/`.

### Tools (`app/tools/`)

All tools are pure functions with no MCP dependency — importable and testable directly.

| Tool | Function | Type | Data Source |
|------|----------|------|-------------|
| `get_weather` | `weather.get_weather(city, units)` | sync | 20-city dict in memory |
| `search_news` | `news.search_news(keyword, limit, source)` | sync | 30-article list in memory |
| `add_event` | `calendar.add_event(title, date, time, desc)` | async | SQLite via SQLAlchemy |
| `list_events` | `calendar.list_events(date, limit)` | async | SQLite via SQLAlchemy |
| `delete_event` | `calendar.delete_event(event_id)` | async | SQLite via SQLAlchemy |
| `calculate` | `calculator.calculate(expression)` | sync | AST safe evaluation |

### Weather (`app/tools/weather.py`)

20 major cities with mock weather data (temperature, humidity, condition, wind_speed). Supports `metric` (Celsius, km/h) and `imperial` (Fahrenheit, mph). Case-insensitive city matching.

### News (`app/tools/news.py`)

30 mock articles (~15 Chinese, ~15 English) from sources: TechCrunch, Reuters, BBC, Bloomberg, The Verge, 新华社, 36氪, TechNode, 财新, InfoQ. Covers AI, climate, EVs, space, health, chips, cybersecurity. Keyword search in title + summary, optional source filter.

### Calculator (`app/tools/calculator.py`)

AST-based safe expression evaluator. Whitelist: `+ - * / % **` operators, `sqrt abs sin cos tan log log10 ceil floor round` functions, `pi e` constants. Explicitly blocks `__import__`, `exec`, `eval`, and any non-whitelisted names. Returns `{status, expression, result}` or error.

### Calendar (`app/tools/calendar.py`)

CRUD operations with SQLite persistence via SQLAlchemy async + aiosqlite. `Base` and `CalendarEvent` ORM model defined here; imported by `app/db/database.py`. Functions use lazy imports of `async_session` to avoid circular dependencies.

### Database (`app/db/database.py`)

Standard async SQLAlchemy pattern: `create_async_engine` → `async_sessionmaker` → `init_db()` calls `Base.metadata.create_all`. Imports `Base` from `app.tools.calendar`.

### Tracing (`app/tracing/setup.py`)

`get_observe()` returns LangFuse's `@observe` decorator if credentials are configured, otherwise returns a no-op passthrough. Credentials read from `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST` env vars via pydantic-settings.

### Config (`app/config.py`)

pydantic-settings `BaseSettings` reading from `.env`. Fields: `langfuse_public_key`, `langfuse_secret_key`, `langfuse_host`, `database_url`, `server_host`, `server_port`. Module-level `settings` singleton.

### Test infrastructure (`tests/conftest.py`)

Sets `DATABASE_URL` env var to `test_calendar.db` before any imports. Two autouse fixtures:
- `reset_config` — overrides `settings.database_url` to the test database
- `reset_calendar_db` (async) — drops and recreates `calendar_events` table before and after each test, ensuring complete isolation between calendar tests

### Eval suite (`tests/eval_suite.py`)

30 test cases across 4 classes. Imports tool functions directly from `app.tools.*` — no MCP wire protocol overhead. Sync tools (weather, news, calculator) use plain `def` tests; async calendar tests use `@pytest.mark.asyncio`.

## Design decisions

- **Tools decoupled from MCP**: Pure functions in `app/tools/` have zero MCP dependency. `app/server.py` wraps them with `@mcp.tool()`. This makes tools directly importable by the eval suite without spinning up MCP protocol.
- **LangFuse optional**: `get_observe()` returns no-op if credentials missing. Server never fails due to tracing config.
- **Calendar uses SQLAlchemy async**: Matches the existing 3 projects' pattern. Lazy imports inside functions avoid circular dependency with `database.py`.
- **AST calculator, not eval()**: Whitelist-based AST walker blocks all dangerous constructs. Test case M9 verifies `__import__` is rejected.
- **No FastAPI**: The MCP SDK provides its own HTTP transport (streamable-http via Starlette). No separate FastAPI instance needed.
- **Transport flexibility**: `main.py` accepts `--http` (streamable-http), `--sse` (legacy SSE), or default (stdio). One codebase, three transport modes.
