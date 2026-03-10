# Required installation: pip install azure-ai-projects azure-identity

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient.from_connection_string(
    conn_str="…",
    credential=DefaultAzureCredential()
)

chat = project.inference.get_chat_completions_client()

response = chat.complete(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are an expert AI assistant for coding."},
        {
            "role": "user",
            "content": (
                "Generate a JavaScript function to fetch data from an API "
                "and handle errors."
            ),
        },
    ],
)

print(response.choices[0].message.content)

# Note: Replace "…" with your actual Azure AI Foundry project connection string.
# The connection string can be found in the Azure AI Foundry portal under your project settings.
# Required environment variable or direct input:
# - Connection string format: "endpoint=https://...;subscriptionId=...;resourceGroup=...;projectName=..."
