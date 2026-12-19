# Alfred Agent

Alfred Agent is a Python-based party planning assistant built with Smolagents. It combines a local Ollama language model with web search, webpage access, menu and catering tools, superhero party themes, and PubMed MCP tools.

## Features

- Runs a `ToolCallingAgent` powered by an Ollama-hosted Qwen model
- Searches the web with DuckDuckGo
- Visits webpages for additional context
- Suggests menus and catering options
- Generates superhero and Gotham-themed party ideas
- Connects to a PubMed MCP server through `uvx`
- Supports Langfuse and SerpAPI integrations

## Prerequisites

- Python 3.11 or newer
- [Ollama](https://ollama.com/) running on `http://localhost:11434`
- [uv](https://docs.astral.sh/uv/) for launching the PubMed MCP server
- A SerpAPI API key for the LangChain search tool
- Optional Langfuse credentials for tracing

## Installation

Clone the repository and install the Python dependencies:

```powershell
git clone https://github.com/biruksendeku/alfred-agent.git
cd alfred-agent
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install smolagents mcp langchain-community python-dotenv langfuse openinference-instrumentation-smolagents
```

Install and start Ollama, then download the configured model:

```powershell
ollama pull qwen2.5:1.5b
ollama serve
```

## Configuration

Create a `.env` file in the project root:

```dotenv
SERPAPI_API_KEY=your_serpapi_api_key

# Optional Langfuse tracing
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

The application also reads variables inherited from the process environment when starting the PubMed MCP server. Do not commit `.env` or credentials to source control.

## Usage

Run the example prompt:

```powershell
python run_agent.py
```

To use a different request, edit the `agent.run(...)` call in `run_agent.py`.

Optional tracing can be enabled by importing or running `track.py` in an instrumented process.

## Project Structure

- `app.py` - Creates the Ollama model, MCP connection, and Smolagents agent
- `run_agent.py` - Runs the example party-planning prompt
- `tools.py` - Defines menus, catering, superhero theme, and search tools
- `track.py` - Configures OpenInference instrumentation for Smolagents
- `moniter.py` - Checks the Langfuse client connection
- `.github/workflows/ci.yml` - Runs Python syntax validation in CI

## CI

GitHub Actions validates Python syntax on pushes and pull requests using Python 3.11.
