#!/bin/bash

# Azure AI Language - Query Question Answering (Custom Question Answering)
# This script queries a deployed Question Answering knowledge base to get answers to user questions

# Placeholder values - replace with your actual values:
# - ENDPOINT: Your Azure AI Language resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com)
# - API_VERSION: API version for Question Answering (e.g., 2021-10-01)
# - KEY: Your Azure AI Language subscription key
# - PROJECT: Name of your Question Answering project (e.g., helpcenter)
# - DEPLOYMENT: Name of your deployment (e.g., production)

ENDPOINT="https://<your-endpoint>"
API_VERSION="<your-api-version>"
KEY="<your-key>"
PROJECT="helpcenter"
DEPLOYMENT="production"

# Query the Question Answering knowledge base
# The :query-knowledgebases endpoint finds the best answers from your deployed knowledge base
# Parameters in the request body:
# - question: The user's question to be answered
# - top: Maximum number of answers to return (default: 3)
# - rankerType: Algorithm for ranking answers ("Default", "QuestionOnly")
# - includeUnstructuredSources: Include answers from unstructured sources (documents)
# - userId: Optional identifier for tracking user queries
curl -sS -X POST \
  "$ENDPOINT/language/:query-knowledgebases?api-version=$API_VERSION&projectName=$PROJECT&deploymentName=$DEPLOYMENT" \
  -H "Content-Type: application/json" \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -d '{
        "question": "How do I request a refund?",
        "top": 3,
        "rankerType": "Default",
        "includeUnstructuredSources": true,
        "userId": "user-123"
      }'

# Response includes:
# - answers: Array of potential answers with confidence scores
# - confidenceScore: Score from 0-1 indicating answer quality
# - source: Origin of the answer (QnA pair, document, etc.)
# - answer: The actual answer text
# - metadata: Additional metadata associated with the answer
