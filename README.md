# Alfred Agent

Alfred Agent is a Python party-planning assistant built with
[Smolagents](https://github.com/huggingface/smolagents). It uses an
OpenAI-compatible LiteLLM model, built-in web tools, custom Gotham-themed party
tools, and a PubMed MCP tool collection.

## Features

- Runs a `ToolCallingAgent` with configurable LiteLLM model settings.
- Searches the web with DuckDuckGo and retrieves webpage content.
- Suggests casual, formal, or superhero menus.
- Finds the highest-rated simulated Gotham catering service.
- Generates classic hero, villain masquerade, and futuristic Gotham party themes.
- Searches PubMed through `pubmedmcp@0.1.3`, launched with `uvx`.
- Supports SerpAPI-backed search and optional Langfuse tracing.
- Includes Python, final-answer, and user-input tools.

## Prerequisites

- Python 3.11 or newer.
- An OpenAI-compatible model server such as [Ollama](https://ollama.com/).
- [uv](https://docs.astral.sh/uv/) with `uvx` available on `PATH`.
- A SerpAPI API key.
- Optional Langfuse credentials for tracing.

## Installation

Clone the repository and install the dependencies:

```powershell
git clone https://github.com/biruksendeku/alfred-agent.git
cd alfred-agent
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install smolagents mcp langchain-community python-dotenv langfuse openinference-instrumentation-smolagents
```

For a local Ollama setup, start Ollama and download the example model:

```powershell
ollama pull qwen2.5:1.5b
ollama serve
```

## Configuration

Copy `.env.example` to `.env` and replace the example values:

```powershell
Copy-Item .env.example .env
```

```dotenv
SERPAPI_API_KEY=your-serpapi-api-key

MODEL_ID="ollama/qwen2.5:1.5b"
API_BASE="http://localhost:11434"

# Optional Langfuse tracing
LANGFUSE_PUBLIC_KEY=pk-lf-your-langfuse-public-key
LANGFUSE_SECRET_KEY=sk-lf-your-langfuse-secret-key
LANGFUSE_HOST=https://cloud.langfuse.com
```

`src/app.py` requires `MODEL_ID` and `API_BASE`. `MODEL_ID` must match a model
supported by your LiteLLM provider, and `API_BASE` must point to that provider's
API endpoint.

The PubMed MCP process starts with Python 3.12 in an isolated `uvx`
environment. Environment variables from the current process are passed to it.
Do not commit `.env` or credentials to source control.

## Usage

Run the included party-planning example:

```powershell
python run_agent.py
```

The example asks the agent to create a playlist for a villain masquerade party
at Wayne Manor. To submit a different request, change the string passed to
`agent.run(...)` in `run_agent.py`.

## Optional Instrumentation

Enable OpenInference instrumentation before running the agent:

```powershell
python -c "from tracker.track import *; from run_agent import agent"
```

Check Langfuse authentication:

```powershell
python tracker\moniter.py
```

## Project Structure

- `src/app.py` - Configures the LiteLLM model, MCP server, and Smolagents agent.
- `src/tools/custom.py` - Defines menu, catering, superhero theme, SerpAPI, and text-summary tools.
- `src/tools/builtin.py` - Creates web, final-answer, Python, and user-input tools.
- `run_agent.py` - Runs the example prompt.
- `tracker/track.py` - Configures OpenInference instrumentation for Smolagents.
- `tracker/moniter.py` - Checks whether the Langfuse client is authenticated.
- `.env.example` - Documents the supported environment variables.
- `.github/workflows/ci.yml` - Runs Python syntax validation in CI.

## CI

GitHub Actions validates Python syntax on pushes and pull requests using Python
3.11.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
