# Required installation: pip install azure-ai-textanalytics

import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

client = TextAnalyticsClient(
    os.environ["AZURE_LANGUAGE_ENDPOINT"],
    AzureKeyCredential(os.environ["AZURE_LANGUAGE_KEY"])
)

docs = ["Bonjour à tous!", "¿Cómo estás?"]

for r in client.detect_language(docs, country_hint="none"):
    print(r.primary_language.name, r.primary_language.iso6391_name, r.confidence_score)

# Note: This example demonstrates language detection using the Azure AI Text Analytics SDK.
# The detect_language method analyzes text and returns the detected language with confidence scores.
# Setting country_hint="none" lets the service auto-detect without geographic bias.
# Required environment variables:
# - AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint
# - AZURE_LANGUAGE_KEY: Your Azure AI Language API key
# The response includes language name (e.g., "French"), ISO code (e.g., "fr"), and confidence score (0-1).
