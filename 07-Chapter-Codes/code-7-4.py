# Azure AI Document Intelligence - Layout Analysis with Key-Value Pairs and Query Fields
# This example demonstrates advanced document analysis features:
# - Layout detection (text, tables, structure)
# - Key-value pair extraction (form fields)
# - Custom query fields for specific data extraction

# Installation:
# pip install azure-ai-documentintelligence

from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import DocumentAnalysisFeature

# Create Document Intelligence client
# Replace placeholder values with your actual endpoint and key
client = DocumentIntelligenceClient(
    endpoint="https://<your-subdomain>.cognitiveservices.azure.com",
    credential=AzureKeyCredential("<KEY>")
)

# Analyze document with advanced features
# prebuilt-layout: Analyzes document structure, text, and tables
with open("form.pdf", "rb") as f:
    poller = client.begin_analyze_document(
        "prebuilt-layout",
        body=f,
        features=[
            DocumentAnalysisFeature.KEY_VALUE_PAIRS,  # Extract form field labels and values
            DocumentAnalysisFeature.QUERY_FIELDS      # Extract custom specified fields
        ],
        query_fields=["CustomerId", "OrderNumber"]    # Custom fields to extract
    )

# Wait for analysis to complete
result = poller.result()

# Result includes:
# - pages: Page-level content (text, lines, words)
# - tables: Detected tables with cells
# - key_value_pairs: Extracted form fields
# - documents: Classified document types with extracted fields
print([d.doc_type for d in result.documents])
