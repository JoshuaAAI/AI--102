# Required installation:
# pip install "azure-ai-evaluation>=1.7.0" "azure-ai-projects>=1.0.0" "azure-identity>=1.17.0"

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.evaluation import evaluate, TaskAdherenceEvaluator
from azure.ai.evaluation.integrations.agent_service import AgentServiceRunConverter

PROJECT_ENDPOINT = "https://<your-foundry>.services.ai.azure.com/api/projects/<ProjectName>"

THREAD_ID = "<thread_id>"  # Captured from a real Agent Service run
RUN_ID = "<run_id>"        # Captured from a real Agent Service run

# Project client to access Agent Service data
project = AIProjectClient(
    endpoint=PROJECT_ENDPOINT,
    credential=DefaultAzureCredential()
)

# Convert a run to structured evaluation rows
converter = AgentServiceRunConverter(project_client=project)

rows = converter.to_evaluation_rows(
    thread_id=THREAD_ID,
    run_id=RUN_ID
)

# Evaluate with one or more evaluators
metrics = evaluate(
    data=rows,
    evaluators=[TaskAdherenceEvaluator()]
)

print(metrics)  # Dictionary with per-row scores and aggregate results

# Note: This example demonstrates evaluating agent runs using the Azure AI Evaluation SDK.
# The AgentServiceRunConverter extracts conversation data from a completed agent run and converts it
# into a structured format suitable for evaluation.
# Required setup:
# - Replace PROJECT_ENDPOINT with your actual Azure AI Foundry project endpoint
# - Replace THREAD_ID and RUN_ID with actual IDs from a completed agent conversation
# - These IDs can be obtained from the Azure AI Foundry portal or from the agent API responses
# The TaskAdherenceEvaluator assesses how well the agent followed its instructions during the conversation.
