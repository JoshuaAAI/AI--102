# Required installation: pip install azure-ai-projects azure-identity

import os

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.agents._models import MessageRole  # Adjust import based on SDK version

PROJECT_ENDPOINT = os.environ["PROJECT_ENDPOINT"]
MODEL_DEPLOYMENT = os.environ["MODEL_DEPLOYMENT_NAME"]

credential = DefaultAzureCredential()
client = AIProjectClient(endpoint=PROJECT_ENDPOINT, credential=credential)

# Create the agent
agent = client.agents.create_agent(
    model=MODEL_DEPLOYMENT,
    name="analyst-agent",
    instructions=(
        "Analyze data and produce concise, factual summaries. "
        "Use tools when they add verifiable evidence."
    )
)

# Create a thread and send a message
thread = client.agents.threads.create()

client.agents.messages.create(
    thread_id=thread.id,
    role=MessageRole.USER,
    content="Summarize the current trends in generative AI."
)

# Execute the run and wait for completion
run = client.agents.runs.create_and_process(
    thread_id=thread.id,
    agent_id=agent.id
)

if run.last_error:
    raise RuntimeError(f"Run failed: {run.last_error}")

# Read the last assistant message
last = client.agents.messages.get_last_message_by_role(
    thread_id=thread.id,
    role=MessageRole.ASSISTANT
)

if last and last.text_messages:
    print(last.text_messages[-1].text.value)

# Note: This example demonstrates the Azure AI Agents API for creating conversational agents.
# Required environment variables:
# - PROJECT_ENDPOINT: Your Azure AI Foundry project endpoint
# - MODEL_DEPLOYMENT_NAME: The name of your model deployment (e.g., gpt-4o, gpt-4o-mini)
# The agent persists across runs and can be reused with different threads for multiple conversations.
