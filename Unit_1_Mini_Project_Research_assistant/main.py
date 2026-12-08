import os
from dotenv import load_dotenv
from smolagents import LiteLLMModel, DuckDuckGoSearchTool, CodeAgent

load_dotenv()

# Define the model
model = LiteLLMModel(
    model_id="ollama_chat/qwen2:7b",
    api_base="http://127.0.0.1:11434",
    num_ctx=8192
)

# Setup the search tool
search_tool = DuckDuckGoSearchTool(
    max_results=5
)

# Combine them into a code agent
agent = CodeAgent(
    tools=[search_tool],
    model=model,
    max_steps=5,
    verbosity_level=2
)

# Run the agent
#Research what Model Context Protocol(MCP) is and explain it's purpose and main components.
result = agent.run(
    "Research what Model Context Protocol(MCP) is and explain it's purpose and main components."
)
print("\nFinal Result :")
print(result)