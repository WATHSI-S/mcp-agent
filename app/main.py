"""Entry point for mcp-agent MCP server.

Usage:
    python -m app.main              # stdio transport (for Claude Code integration)
    python -m app.main --http       # streamable-http transport
    python -m app.main --http --port 8100
    python -m app.main --sse        # SSE transport (legacy)
"""

import sys
import asyncio

from starlette.responses import HTMLResponse
from starlette.routing import Route

from app.db.database import init_db
from app.server import create_server, STATUS_PAGE


async def homepage(request):
    return HTMLResponse(STATUS_PAGE)


def main():
    transport = "stdio"
    host = "127.0.0.1"
    port = 8000

    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--http":
            transport = "streamable-http"
        elif args[i] == "--sse":
            transport = "sse"
        elif args[i] == "--port" and i + 1 < len(args):
            port = int(args[i + 1])
            i += 1
        elif args[i] == "--host" and i + 1 < len(args):
            host = args[i + 1]
            i += 1
        i += 1

    # Initialize database
    asyncio.run(init_db())

    mcp = create_server(host=host, port=port)

    if transport == "streamable-http":
        # Add homepage route then run the Starlette app
        app = mcp.streamable_http_app()
        app.routes.insert(0, Route("/", homepage, methods=["GET"]))
        import uvicorn
        uvicorn.run(app, host=host, port=port, log_level="info")
    else:
        mcp.run(transport=transport)


if __name__ == "__main__":
    main()
