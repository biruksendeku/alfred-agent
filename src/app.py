from dotenv import load_dotenv

load_dotenv()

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

from tools.custom import (
    suggest_menu,
    catering_service_tool,
    SuperheroPartyThemeTool,
    search_tool,
)
from tools.builtin import (
    web_searching_tool,
    web_retrieval_tool,
    final_answer_tool,
    python_tool,
    user_input_tool,
)
from tools.custom import summarize_text

MODEL_ID = os.environ["MODEL_ID"]
API_BASE = os.environ["API_BASE"]

model = LiteLLMModel(
    model_id=MODEL_ID,
    # model_id="ollama_chat/qwen2.5:1.5b", # when using CodeAgent
    api_base=API_BASE,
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
        tools=[
            DuckDuckGoSearchTool(),
            VisitWebpageTool(),
            suggest_menu,
            catering_service_tool,
            SuperheroPartyThemeTool(),
            FinalAnswerTool(),
            search_tool,
            summarize_text,
            web_searching_tool,
            web_retrieval_tool,
            final_answer_tool,
            python_tool,
            user_input_tool,
            *tool_collection.tools,
        ],
        model=model,
        max_steps=10,
        verbosity_level=2,
        add_base_tools=True,
    )
