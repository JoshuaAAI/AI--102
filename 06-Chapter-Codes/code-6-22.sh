#!/bin/bash

# Azure AI Language - Update Question Answering Sources (Authoring API)
# This script adds or updates knowledge base sources using PATCH operations

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - API_VERSION_AUTH: Authoring API version (e.g., 2021-10-01)
# - KEY: Your Azure AI Language subscription key

ENDPOINT="https://<your-endpoint>"
API_VERSION_AUTH="<your-authoring-api-version>"
KEY="<your-key>"

# Update Question Answering sources using PATCH operations
# The authoring API allows you to manage knowledge base sources
# Supports operations: "add", "replace", "remove"
# Source types include:
# - url: Web page URLs to extract QnA pairs from
# - file: Uploaded documents (PDF, Word, Excel, etc.)
# - qna: Manual QnA pairs
curl -sS -X PATCH \
  "$ENDPOINT/language/authoring/query-knowledgebases/projects/helpcenter/sources?api-version=$API_VERSION_AUTH" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d '[
        {
          "op": "add",
          "value": {
            "displayName": "Refund policy",
            "sourceKind": "url",
            "sourceUri": "https://contoso.com/policies/refunds"
          }
        },
        {
          "op": "replace",
          "value": {
            "displayName": "Terms",
            "refresh": true,
            "sourceKind": "url",
            "sourceUri": "https://contoso.com/terms"
          }
        }
      ]'

# After updating sources:
# 1. Train the knowledge base to process the new/updated sources
# 2. Deploy the updated model to make changes available for querying
# 3. The "refresh" property re-crawls the URL for updated content
