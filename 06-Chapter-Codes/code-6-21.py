# Azure AI Language - Question Answering (SDK)
# This example demonstrates how to query a deployed Question Answering knowledge base using the Python SDK

# Installation:
# pip install azure-ai-language-questionanswering

import os
from azure.core.credentials import AzureKeyCredential
from azure.ai.language.questionanswering import QuestionAnsweringClient

# Environment variables required:
# AZURE_LANGUAGE_ENDPOINT: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# AZURE_LANGUAGE_KEY: Your Azure AI Language subscription key
endpoint = os.environ["AZURE_LANGUAGE_ENDPOINT"]
key = os.environ["AZURE_LANGUAGE_KEY"]

# Create the Question Answering client
qa = QuestionAnsweringClient(endpoint, AzureKeyCredential(key))

# Query the knowledge base
# Parameters:
# - question: The user's question to be answered
# - project_name: Name of your Question Answering project
# - deployment_name: Name of your deployment (e.g., production, test)
# - top: Maximum number of answers to return
response = qa.get_answers(
    question="How do I request a refund?",
    project_name="helpcenter",
    deployment_name="production",
    top=3
)

# Filter answers by confidence threshold
# Only show answers with confidence >= 0.60 (60%)
THRESHOLD = 0.60
candidates = [a for a in response.answers if a.confidence >= THRESHOLD]

# Display results
if not candidates:
    print("No answer meets the confidence threshold; ask for clarification or show alternatives.")
else:
    for ans in candidates:
        # Each answer includes:
        # - confidence: Score from 0-1 indicating answer quality
        # - answer: The actual answer text
        # - source: Origin of the answer (QnA pair, document, etc.)
        print(f"{ans.confidence:.2f}  {ans.answer}  [{ans.source}]")
