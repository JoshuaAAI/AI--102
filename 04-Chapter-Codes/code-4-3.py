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
    research_agent = ChatCompletionAgent(
        name="research_agent",
        instructions="Collect three verified facts with references."
    )

    # Managed Foundry agent for compliance validation
    project_client = AIProjectClient(
        endpoint=PROJECT_ENDPOINT,
        credential=DefaultAzureCredential()
    )

    validation_def = project_client.agents.create_agent(
        model=MODEL_DEPLOYMENT,
        name="validation_agent",
        instructions="Validate facts for accuracy and compliance with corporate policy."
    )

    validation_agent = AzureAIAgent(client=project_client, definition=validation_def)

    # Coordinator orchestration (research → validation)
    orchestration = SequentialOrchestration(members=[research_agent, validation_agent])

    runtime = InProcessRuntime()
    await runtime.start()

    result = await orchestration.invoke(
        task="Prepare a compliance-checked summary of recent AI regulations.",
        runtime=runtime
    )

    print(await result.get())

    await runtime.stop_when_idle()


if __name__ == "__main__":
    asyncio.run(main())

# Note: This example demonstrates a compliance-validation workflow using multi-agent orchestration.
# The research agent collects verified facts, then the validation agent checks them for accuracy and policy compliance.
# This pattern is useful for enterprise scenarios requiring regulatory compliance and fact-checking.
# Required environment variables:
# - PROJECT_ENDPOINT: Your Azure AI Foundry project endpoint
# - MODEL_DEPLOYMENT_NAME: The name of your model deployment (e.g., gpt-4o, gpt-4o-mini)
