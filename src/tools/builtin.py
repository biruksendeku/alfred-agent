from smolagents import (
    DuckDuckGoSearchTool,
    VisitWebpageTool,
    FinalAnswerTool,
    PythonInterpreterTool,
    UserInputTool,
)

web_searching_tool = DuckDuckGoSearchTool()
web_retrieval_tool = VisitWebpageTool()
final_answer_tool = FinalAnswerTool()
python_tool = PythonInterpreterTool(
    authorized_imports=["math", "statistics", "json", "re"],
    timeout_seconds=10,
)
user_input_tool = UserInputTool()
