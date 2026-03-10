# Azure AI Document Intelligence - Train Custom Model and Analyze Document
# This example demonstrates:
# 1. Training a custom neural document model
# 2. Using the trained model to analyze documents

# Installation:
# pip install azure-ai-documentintelligence

import os
import uuid

from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import (
    DocumentIntelligenceAdministrationClient,
    DocumentIntelligenceClient,
)
from azure.ai.documentintelligence.models import (
    BuildDocumentModelRequest,
    DocumentBuildMode,
    AzureBlobContentSource,
)

# Environment variables required:
# DI_ENDPOINT: Your Document Intelligence endpoint (e.g., https://your-subdomain.cognitiveservices.azure.com)
# DI_KEY: Your Document Intelligence subscription key
# TRAIN_SAS: Azure Blob Storage container URL with SAS token containing training documents
endpoint = os.environ["DI_ENDPOINT"]
key = os.environ["DI_KEY"]

# Create administration client for model management
admin = DocumentIntelligenceAdministrationClient(
    endpoint, AzureKeyCredential(key)
)

# Build a custom neural document model
# Neural models use deep learning for better accuracy with varied layouts
# Training data: At least 5 sample documents in Azure Blob Storage
req = BuildDocumentModelRequest(
    model_id=f"po-neural-{uuid.uuid4().hex[:6]}",  # Unique model ID
    build_mode=DocumentBuildMode.NEURAL,            # Neural (better) or Template (faster)
    azure_blob_source=AzureBlobContentSource(
        container_url=os.environ["TRAIN_SAS"]      # Blob container with training documents
    ),
)

# Train the model (this may take several minutes)
model = admin.begin_build_document_model(req).result()

# Create client for document analysis
client = DocumentIntelligenceClient(endpoint, AzureKeyCredential(key))

# Analyze a document using the newly trained custom model
with open("po_sample.pdf", "rb") as f:
    result = client.begin_analyze_document(
        model.model_id, body=f
    ).result()

# Result includes extracted fields specific to your custom model
# document.fields contains the custom fields defined during training
print(model.model_id, [d.doc_type for d in result.documents])
