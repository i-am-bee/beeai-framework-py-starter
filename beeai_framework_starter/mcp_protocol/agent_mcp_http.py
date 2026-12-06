import asyncio

from beeai_framework.agents.requirement import RequirementAgent
from beeai_framework.backend import ChatModel
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool
from beeai_framework.tools.mcp import MCPTool
from dotenv import load_dotenv
from mcp.client.streamable_http import streamable_http_client

load_dotenv()


async def main() -> None:
    # The BeeAI Framework documentation MCP server; keep only its read-only tools.
    mcp_tools = await MCPTool.from_client(streamable_http_client("https://framework.beeai.dev/mcp"))
    docs_tools = [tool for tool in mcp_tools if tool.name != "submit_feedback"]

    agent = RequirementAgent(
        llm=ChatModel.from_name("ollama:granite3.3:8b"),
        tools=docs_tools,
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool, ChatModel])],
    )

    prompt = "Why should I use the Requirement Agent?"
    print(f"User: {prompt}")
    response = await agent.run(prompt)
    print(f"Agent: {response.last_message.text}")


if __name__ == "__main__":
    asyncio.run(main())
