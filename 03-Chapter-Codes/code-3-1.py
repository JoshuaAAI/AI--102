"""
Installation:
    pip install azure-ai-evaluation

Requirements:
    - Python 3.9 or later
    - Azure OpenAI resource with a deployed model
"""

from azure.ai.evaluation import RelevanceEvaluator

# Model configuration (e.g., Azure OpenAI endpoint and deployment)
model_config = {
    "azure_endpoint": "https://YOUR_RESOURCE_NAME.openai.azure.com/",
    "api_key": "YOUR_API_KEY",
    "azure_deployment": "YOUR_DEPLOYMENT_NAME"
}

evaluator = RelevanceEvaluator(model_config)

# Evaluate relevance for a simple query-response pair
score = evaluator(
    query="What is the capital of Argentina?",
    response="Buenos Aires."
)

print(score)
