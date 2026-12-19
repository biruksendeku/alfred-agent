from smolagents import (
    ToolCallingAgent,
    LiteLLMModel,
    DuckDuckGoSearchTool,
    FinalAnswerTool,
    VisitWebpageTool,
    ToolCollection,
)
import os
from mcp import StdioServerParameters
from tools import (
    suggest_menu,
    catering_service_tool,
    SuperheroPartyThemeTool,
    search_tool,
)

model = LiteLLMModel(
    model_id="ollama/qwen2.5:1.5b",
    # model_id="ollama_chat/qwen2.5:1.5b", # when using CodeAgent
    api_base="http://localhost:11434",
    max_tokens=2048,
    num_ctx=8192,
    max_steps=3,
    planning_interval=2,
)

server_parameters = StdioServerParameters(
    command="uvx",
    args=["--quiet", "pubmedmcp@0.1.3"],
    env={"UV_PYTHON": "3.12", **os.environ},
)

with ToolCollection.from_mcp(
    server_parameters, trust_remote_code=True
) as tool_collection:
    agent = ToolCallingAgent(
        tools=[*tool_collection.tools], model=model, add_base_tools=True
    )
    agent.run("Please find a remedy for hangover.")

# Alfred, the butler, preparing the menu for the party
agent = ToolCallingAgent(
    tools=[
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        suggest_menu,
        catering_service_tool,
        SuperheroPartyThemeTool(),
        FinalAnswerTool(),
        search_tool,
    ],
    model=model,
    max_steps=10,
    verbosity_level=2,
)
