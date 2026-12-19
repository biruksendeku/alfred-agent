from smolagents import (
    ToolCallingAgent,
    LiteLLMModel,
    DuckDuckGoSearchTool,
    FinalAnswerTool,
    VisitWebpageTool,
)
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
