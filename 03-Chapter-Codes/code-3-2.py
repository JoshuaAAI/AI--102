# Required installation: pip install azure-ai-projects azure-identity

import os

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import Evaluation, InputDataset

# Create the project client using the project endpoint and default credentials
project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)

# Upload dataset
dataset_id = project_client.datasets.upload_file(
    file_path="testset.jsonl",
    display_name="TestSet July",
    version="v1"
)

# Define evaluators configuration (example for relevance and safety)
evaluators = [
    {
        "evaluator_id": "RelevanceEvaluator",
        "input_mapping": {"query": "query", "response": "response"}
    },
    {
        "evaluator_id": "SafetyEvaluator",
        "input_mapping": {"response": "response"}
    }
]

evaluation = Evaluation(
    display_name="Cloud Evaluation",
    description="Relevance and safety test",
    data=InputDataset(id=dataset_id),
    evaluators=evaluators,
)

response = project_client.evaluations.create(
    evaluation,
    headers={
        "model-endpoint": os.environ["MODEL_ENDPOINT"],
        "api-key": os.environ["MODEL_API_KEY"],
    },
)

print("Evaluation submitted:", response.name, "Status:", response.status)

# Note: The evaluation runs asynchronously in the cloud.
# You can monitor progress and view results in Azure AI Foundry portal.
# Required environment variables:
# - PROJECT_ENDPOINT: Your Azure AI Foundry project endpoint
# - MODEL_ENDPOINT: The endpoint of the model to use for evaluation
# - MODEL_API_KEY: The API key for the model
