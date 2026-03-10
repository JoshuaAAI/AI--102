# Required installation:
# pip install "semantic-kernel>=1.0.0" "azure-ai-projects>=1.0.0" "azure-identity>=1.17.0"

import asyncio
import os

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

from semantic_kernel.agents.orchestration import SequentialOrchestration, InProcessRuntime
from semantic_kernel.agents.chat_completion import ChatCompletionAgent
from semantic_kernel.agents.azure_ai.azure_ai_agent import AzureAIAgent, AzureAIAgentSettings

PROJECT_ENDPOINT = os.environ["PROJECT_ENDPOINT"]
MODEL_DEPLOYMENT = os.environ["MODEL_DEPLOYMENT_NAME"]


async def main():
    # Local SK agent for research
    researcher = ChatCompletionAgent(
        name="research_agent",
        instructions="Collect exactly 3 relevant facts with short references."
    )

    # Foundry project client for managed agents
    project_client = AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=DefaultAzureCredential()
    )

    # Managed Foundry agent for writing
    writer_def = project_client.agents.create_agent(
        model=MODEL_DEPLOYMENT,
        name="writer_agent",
        instructions="Draft clear, well-structured text using provided facts."
    )

    writer = AzureAIAgent(client=project_client, definition=writer_def)

    # Orchestration: research → writing
    orchestration = SequentialOrchestration(members=[researcher, writer])

    runtime = InProcessRuntime()
    await runtime.start()

    result = await orchestration.invoke(
        task="Summarize current advances in multi-agent AI systems.",
        runtime=runtime
    )

    print(await result.get())

    await runtime.stop_when_idle()


if __name__ == "__main__":
    asyncio.run(main())

# Note: This example demonstrates multi-agent orchestration using Semantic Kernel.
# It combines a local Semantic Kernel agent (researcher) with an Azure AI Foundry managed agent (writer).
# The sequential orchestration ensures the research agent runs first, then passes results to the writer agent.
# Required environment variables:
# - PROJECT_ENDPOINT: Your Azure AI Foundry project endpoint
# - MODEL_DEPLOYMENT_NAME: The name of your model deployment (e.g., gpt-4o, gpt-4o-mini)
