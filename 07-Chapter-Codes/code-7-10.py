# Azure AI Content Understanding - Document Analysis with Polling (Preview)
# This example demonstrates:
# 1. Submitting a document for analysis
# 2. Polling for completion
# 3. Accessing structured results (tables, text, etc.)

# Installation:
# pip install requests

import os
import time
import requests

# Environment variables required:
# CU_ENDPOINT: Your Azure AI Content Understanding endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# CU_KEY: Your subscription key
endpoint = os.environ["CU_ENDPOINT"]
key = os.environ["CU_KEY"]

headers = {
    "Ocp-Apim-Subscription-Key": key,
    "Content-Type": "application/json",
}

# Submit document analysis request
# The API is asynchronous - returns immediately with operation URL
response = requests.post(
    f"{endpoint}/contentunderstanding/analyzers/prebuilt-documentAnalyzer:analyze?api-version=2025-05-01-preview",
    headers=headers,
    json={"url": "https://.../invoice.pdf"},  # Document URL (public or with SAS token)
)

# Get the operation URL for status polling
operation = response.headers["Operation-Location"]

# Poll for completion
# Status transitions: NotStarted -> Running -> Succeeded/Failed/Canceled
while True:
    result = requests.get(operation, headers=headers).json()
    if result.get("status") in ("Succeeded", "Failed", "Canceled"):
        break
    time.sleep(1)  # Wait 1 second before next poll

# Access structured results
# Result structure:
# - result.contents[]: Document content with pages, paragraphs, tables
# - result.contents[].tables[]: Detected tables
# - result.contents[].tables[].cells[]: Table cells with content
print(result["result"]["contents"][0]["tables"][0]["cells"][0]["content"])

# Additional result properties:
# - result.contents[].text: Extracted text
# - result.contents[].keyValuePairs: Form fields
# - result.contents[].sections: Document sections and hierarchy
