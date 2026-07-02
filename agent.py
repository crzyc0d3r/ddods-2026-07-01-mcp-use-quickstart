"""Connect any LLM to any MCP server in 3 steps with mcp-use.

Recreation of the "Connect any LLM to any MCP server" section of the
Daily Dose of Data Science newsletter (2026-07-01). The code in the email
was a screenshot, so it is re-implemented here from the mcp-use docs.
Credit: DDODS (https://www.dailydoseofds.com) and https://github.com/mcp-use/mcp-use

Steps:
  1. Define your MCP server(s) in a config (see mcp_config.json).
  2. Pick any LangChain-compatible LLM (OpenAI, Anthropic, Ollama, ...).
  3. Create an MCPAgent and run a natural-language task.

Requires an API key for your chosen LLM, e.g.:
  export OPENAI_API_KEY="sk-..."   # placeholder - use your own key
Or run fully local with Ollama (see README).
"""

import asyncio
import json
from pathlib import Path

from langchain_openai import ChatOpenAI
from mcp_use import MCPAgent, MCPClient


async def main() -> None:
    # Step 1: MCP server config (filesystem server over /tmp as a demo)
    config = json.loads(Path("mcp_config.json").read_text())
    client = MCPClient.from_dict(config)

    # Step 2: any LangChain-compatible LLM
    llm = ChatOpenAI(model="gpt-4o")

    # Step 3: agent = LLM + MCP tools
    agent = MCPAgent(llm=llm, client=client, max_steps=15)

    result = await agent.run("List all files in the directory")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
