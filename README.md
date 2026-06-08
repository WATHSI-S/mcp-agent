# MCP 智能工具 Agent

基于 MCP 协议的多工具智能 Agent Server，提供天气查询、新闻搜索、日程管理、科学计算器 4 个工具，支持 stdio 和 HTTP 双传输模式，接入 LangFuse 全链路追踪。

**技术栈**：Python · MCP SDK (FastMCP) · SQLAlchemy + aiosqlite · LangFuse · pytest

## 快速开始

```bash
cd mcp-agent
cp .env.example .env          # 编辑 .env，填写 LangFuse 密钥（可选）
pip install -e .
```

### 启动服务

```bash
# stdio 模式（Claude Code 集成）
python -m app.main

# HTTP 模式（远程访问）
python -m app.main --http --port 8100
```

### 运行评测

```bash
pytest tests/eval_suite.py -v   # 30 条用例
```

## 工具列表

| 工具 | 功能 | 示例 |
|------|------|------|
| `get_weather` | 查询 20 个主要城市天气 | `get_weather("Beijing")` |
| `search_news` | 搜索 30 篇中英文模拟新闻 | `search_news("AI", source="TechCrunch")` |
| `add_event` | 添加日历事件 | `add_event("会议", "2026-06-10", "14:30")` |
| `list_events` | 列出日历事件 | `list_events(date="2026-06-10")` |
| `delete_event` | 删除日历事件 | `delete_event("abc123def456")` |
| `calculate` | AST 安全求值数学表达式 | `calculate("(2+3)*4 + sqrt(144)")` |

## MCP Resources

| URI | 内容 |
|-----|------|
| `server://info` | 服务器信息：版本、运行时间、工具列表 |
| `server://tools` | 所有工具的元数据描述 |

## 项目亮点

- **MCP 协议完整实现**：Tools + Resources 原语，stdio / streamable-http / SSE 三种 Transport
- **安全计算器**：基于 Python AST 的安全求值引擎（非 eval），算子+函数白名单，拦截恶意代码
- **LangFuse 全链路追踪**：每个工具调用自动记录延迟、输入输出、状态
- **30 条评测体系**：覆盖正常路径、边界条件、错误处理、安全性验证
- **工程解耦**：工具函数零 MCP 依赖，可脱离协议独立测试和复用

## 架构

```
Transport        stdio / streamable-http / sse
    ↓
MCP Server       FastMCP: @mcp.tool() × 6 + @mcp.resource() × 2
    ↓
Tool Functions   weather.py / news.py / calendar.py / calculator.py
    ↓
Data             SQLite (calendar_events)
Cross-cutting    LangFuse @observe
```

## 目录结构

```
app/
├── main.py              # 入口
├── config.py            # pydantic-settings
├── server.py            # FastMCP 实例 + 工具注册
├── tools/               # 纯函数工具（零 MCP 依赖）
│   ├── weather.py       # 20 城市天气
│   ├── news.py          # 30 篇新闻搜索
│   ├── calendar.py      # 日程 CRUD + ORM
│   └── calculator.py    # AST 安全求值
├── resources/           # 资源定义
├── db/                  # 数据库引擎
└── tracing/             # LangFuse 初始化
tests/
└── eval_suite.py        # 30 条评测用例
```
