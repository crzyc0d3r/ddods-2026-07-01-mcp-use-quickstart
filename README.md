# mcp-use Quickstart — Connect Any LLM to Any MCP Server

Recreation of the **"Connect any LLM to any MCP server"** section of the [Daily Dose of Data Science](https://www.dailydoseofds.com) newsletter (2026-07-01), by Avi Chawla & Akshay Pachaar. All credit to DDODS and the [mcp-use](https://github.com/mcp-use/mcp-use) project. The snippet in the email was published as an image, so it is re-implemented here from the mcp-use documentation.

MCP servers give LLMs tools (filesystem, browsers, APIs...), but most clients lock you into a specific vendor app. [mcp-use](https://github.com/mcp-use/mcp-use) is an open-source library that connects **any** LangChain-compatible LLM to **any** MCP server in three steps:

1. Describe your MCP server(s) in a config dict/JSON (`mcp_config.json` — demo uses the filesystem server over `/tmp`).
2. Pick your LLM (`ChatOpenAI`, `ChatAnthropic`, `ChatOllama` for fully local, ...).
3. Wrap both in an `MCPAgent` and `run()` a natural-language task.

## Run

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."   # placeholder - use your own key (never commit keys)
python agent.py
```

Node.js is required (`npx` launches the demo MCP server).

### Fully local variant

```python
from langchain_ollama import ChatOllama
llm = ChatOllama(model="llama3.1")
```

## Links

- mcp-use: https://github.com/mcp-use/mcp-use
- Newsletter: https://www.dailydoseofds.com
