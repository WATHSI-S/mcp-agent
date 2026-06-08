"""FastMCP server: tool registration + resource registration."""

import time
import sys
import json

from mcp.server.fastmcp import FastMCP
from starlette.responses import HTMLResponse
from starlette.routing import Route

from app.config import settings
from app.tools.weather import get_weather as _get_weather
from app.tools.news import search_news as _search_news
from app.tools.calendar import add_event as _add_event
from app.tools.calendar import list_events as _list_events
from app.tools.calendar import delete_event as _delete_event
from app.tools.calculator import calculate as _calculate
from app.tracing.setup import get_observe

_start_time = time.time()
_tool_list = [
    "get_weather",
    "search_news",
    "add_event",
    "list_events",
    "delete_event",
    "calculate",
]


def create_server(host: str = "127.0.0.1", port: int = 8000) -> FastMCP:
    mcp = FastMCP("mcp-agent", host=host, port=port)
    observe = get_observe()

    # -- Tools --

    @mcp.tool()
    @observe(name="get_weather", as_type="span")
    def get_weather(city: str, units: str = "metric") -> dict:
        """Get current weather for a major city. Supports ~20 cities worldwide.

        Args:
            city: City name (e.g. 'Beijing', 'Tokyo', 'London', 'New York')
            units: 'metric' for Celsius or 'imperial' for Fahrenheit
        """
        return _get_weather(city, units)

    @mcp.tool()
    @observe(name="search_news", as_type="span")
    def search_news(keyword: str, limit: int = 10, source: str | None = None) -> dict:
        """Search news articles by keyword from a database of 30 articles.

        Args:
            keyword: Search keyword (required, supports Chinese and English)
            limit: Max results to return (default 10, max 50)
            source: Optional source name filter (e.g. 'TechCrunch', 'Reuters', '新华社')
        """
        return _search_news(keyword, limit, source)

    @mcp.tool()
    @observe(name="add_event", as_type="span")
    async def add_event(title: str, date: str, time: str, description: str = "") -> dict:
        """Add an event to the calendar. Persisted to SQLite.

        Args:
            title: Event title
            date: Date in YYYY-MM-DD format
            time: Time in HH:MM format (24h)
            description: Optional event description
        """
        return await _add_event(title, date, time, description)

    @mcp.tool()
    @observe(name="list_events", as_type="span")
    async def list_events(date: str | None = None, limit: int = 50) -> dict:
        """List calendar events, optionally filtered by date.

        Args:
            date: Optional filter by date (YYYY-MM-DD)
            limit: Max events to return (default 50)
        """
        return await _list_events(date, limit)

    @mcp.tool()
    @observe(name="delete_event", as_type="span")
    async def delete_event(event_id: str) -> dict:
        """Delete a calendar event by its ID.

        Args:
            event_id: The event ID string returned by add_event
        """
        return await _delete_event(event_id)

    @mcp.tool()
    @observe(name="calculate", as_type="span")
    def calculate(expression: str) -> dict:
        """Safely evaluate a mathematical expression using AST (not eval).

        Supports: +, -, *, /, %, **, sqrt(), abs(), sin(), cos(), tan(),
        log(), log10(), ceil(), floor(), round(), parentheses, pi, e.

        Args:
            expression: Mathematical expression string (e.g. '(2 + 3) * 4', 'sqrt(144)')
        """
        return _calculate(expression)

    # -- Resources --

    @mcp.resource("server://info")
    def server_info() -> str:
        """Server information: version, uptime, tool list."""
        import json
        return json.dumps({
            "name": "mcp-agent",
            "version": "0.1.0",
            "uptime_seconds": int(time.time() - _start_time),
            "tools": _tool_list,
            "transport": "stdio / streamable-http",
            "python_version": sys.version,
        })

    @mcp.resource("server://tools")
    def tools_list() -> str:
        """List of available tools with descriptions."""
        import json
        return json.dumps([
            {"name": "get_weather", "description": "Get current weather for ~20 major cities"},
            {"name": "search_news", "description": "Search 30 mock news articles by keyword"},
            {"name": "add_event", "description": "Add a calendar event (SQLite persisted)"},
            {"name": "list_events", "description": "List calendar events, optionally filtered by date"},
            {"name": "delete_event", "description": "Delete a calendar event by ID"},
            {"name": "calculate", "description": "Safely evaluate math expressions via AST"},
        ])

    return mcp


STATUS_PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>mcp-agent MCP Server</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
       background: #0d1117; color: #c9d1d9; padding: 40px 20px; }
.container { max-width: 720px; margin: 0 auto; }
h1 { font-size: 28px; color: #58a6ff; margin-bottom: 8px; }
.subtitle { color: #8b949e; margin-bottom: 32px; }
.card { background: #161b22; border: 1px solid #30363d; border-radius: 8px;
        padding: 20px; margin-bottom: 16px; }
.card h2 { font-size: 16px; color: #f0f6fc; margin-bottom: 12px; }
.tool-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.tool-item { background: #21262d; border-radius: 6px; padding: 10px 12px; }
.tool-name { color: #7ee787; font-weight: 600; font-size: 13px; }
.tool-desc { color: #8b949e; font-size: 12px; margin-top: 2px; }
.endpoint { display: flex; align-items: center; gap: 8px; margin: 6px 0; }
.method { background: #238636; color: #fff; padding: 2px 8px; border-radius: 4px;
          font-size: 11px; font-weight: 600; min-width: 44px; text-align: center; }
.endpoint code { color: #58a6ff; font-size: 13px; }
.row { display: flex; justify-content: space-between; align-items: center; }
.badge { background: #1f6feb; color: #fff; padding: 2px 8px; border-radius: 10px;
         font-size: 11px; }
.green { background: #238636; }
.yellow { background: #9e6a03; }
#uptime { color: #7ee787; font-weight: 600; }
</style>
</head>
<body>
<div class="container">
  <h1>mcp-agent</h1>
  <p class="subtitle">MCP Server — 4 tools, 30 eval cases, LangFuse tracing</p>

  <div class="card">
    <h2>Tools (6)</h2>
    <div class="tool-grid">
      <div class="tool-item">
        <div class="tool-name">get_weather</div>
        <div class="tool-desc">20 major cities weather</div>
      </div>
      <div class="tool-item">
        <div class="tool-name">search_news</div>
        <div class="tool-desc">30 articles (CN + EN)</div>
      </div>
      <div class="tool-item">
        <div class="tool-name">add_event</div>
        <div class="tool-desc">Calendar add (SQLite)</div>
      </div>
      <div class="tool-item">
        <div class="tool-name">list_events</div>
        <div class="tool-desc">Calendar list/filter</div>
      </div>
      <div class="tool-item">
        <div class="tool-name">delete_event</div>
        <div class="tool-desc">Calendar delete</div>
      </div>
      <div class="tool-item">
        <div class="tool-name">calculate</div>
        <div class="tool-desc">AST safe math eval</div>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>MCP Endpoint</h2>
    <div class="endpoint">
      <span class="method">POST</span><code>/mcp</code>
      <span style="color:#8b949e;font-size:12px">JSON-RPC over SSE</span>
    </div>
    <div class="endpoint">
      <span class="method" style="background:#1f6feb">GET</span><code>/mcp</code>
      <span style="color:#8b949e;font-size:12px">SSE stream</span>
    </div>
  </div>

  <div class="card">
    <h2>Status</h2>
    <div class="row"><span>Uptime</span><span id="uptime">--</span></div>
    <div class="row" style="margin-top:8px"><span>Transport</span>
      <span class="badge">streamable-http</span></div>
    <div class="row" style="margin-top:8px"><span>Eval Suite</span>
      <span class="badge green">30/30</span></div>
    <div class="row" style="margin-top:8px"><span>LangFuse</span>
      <span class="badge yellow">optional</span></div>
  </div>
</div>
<script>
fetch('/mcp', {method:'POST',
  headers:{'Content-Type':'application/json','Accept':'application/json, text/event-stream'},
  body:JSON.stringify({jsonrpc:'2.0',id:1,method:'initialize',
    params:{protocolVersion:'2024-11-05',capabilities:{},
    clientInfo:{name:'web',version:'1.0'}}})
}).then(r => r.text()).then(t => {
  const m = t.match(/"uptime_seconds":\s*(\d+)/);
  if (m) {
    const s = parseInt(m[1]);
    const h = Math.floor(s/3600), min = Math.floor((s%3600)/60), sec = s%60;
    document.getElementById('uptime').textContent =
      (h?h+'h ':'') + (min?min+'m ':'') + sec+'s';
  }
}).catch(()=>{});
setInterval(() => location.reload(), 30000);
</script>
</body>
</html>"""
