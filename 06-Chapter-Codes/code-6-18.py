# Required installation: pip install azure-ai-language-conversations

import os
import time
from azure.core.credentials import AzureKeyCredential
from azure.ai.language.conversations import ConversationAnalysisClient

endpoint = os.environ["AZURE_LANGUAGE_ENDPOINT"]
key = os.environ["AZURE_LANGUAGE_KEY"]

client = ConversationAnalysisClient(endpoint, AzureKeyCredential(key))

def analyze_text(text: str):
    task = {
        "kind": "Conversation",
        "analysisInput": {
            "conversationItem": {
                "id": "1",
                "participantId": "user",
                "language": "en",
                "modality": "text",
                "text": text
            }
        },
        "parameters": {
            "projectName": "restaurant-bot",
            "deploymentName": "production",
            "verbose": True,
            "stringIndexType": "TextElement_V8"
        }
    }

    for attempt in range(3):
        try:
            return client.analyze_conversation(task=task)
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)

result = analyze_text("Book a table for two tomorrow at 8 pm")

pred = result["result"]["prediction"]

print(pred["topIntent"])
for ent in pred.get("entities", []):
    print(ent["category"], ent.get("text"), ent.get("confidenceScore"))

# Note: This example demonstrates Conversational Language Understanding (CLU) using Azure AI Language SDK.
# The ConversationAnalysisClient analyzes user input to extract intent and entities.
# Required environment variables:
# - AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint
# - AZURE_LANGUAGE_KEY: Your Azure AI Language API key
# Required setup:
# - Create and train a CLU project in Azure AI Language Studio (project name: "restaurant-bot")
# - Deploy the trained model (deployment name: "production")
# Features:
# - Retry logic with exponential backoff for transient failures (3 attempts)
# - Verbose mode returns detailed confidence scores
# The result includes:
# - topIntent: The primary intent identified (e.g., "BookTable", "CancelReservation")
# - entities: Extracted information (e.g., category="DateTime", text="tomorrow at 8 pm", confidenceScore=0.95)
# Useful for building intelligent chatbots and conversational applications.
