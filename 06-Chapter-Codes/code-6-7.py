# Required installation: pip install azure-ai-textanalytics
# Note: This code assumes a TextAnalyticsClient has been created as 'client'
# See code-6-2.py for client initialization example

res = client.recognize_pii_entities(
    ["Llama a Pablo Piovano al 3493415005 o ppiova@hotmail.com"],
    language="es"
)

for r in res:
    print("Redacted:", r.redacted_text)
    for e in r.entities:
        print(e.text, e.category, e.confidence_score)

# Note: This example demonstrates PII (Personally Identifiable Information) detection using Azure AI Text Analytics SDK.
# The recognize_pii_entities method identifies and extracts PII from text.
# The response includes:
# - r.redacted_text: Original text with PII replaced by asterisks (e.g., "Llama a ****** al ******")
# - e.text: The detected PII text (e.g., "Pablo Piovano", "3493415005", "ppiova@hotmail.com")
# - e.category: The PII category (e.g., "Person", "PhoneNumber", "Email")
# - e.confidence_score: Confidence level (0-1) for the detection
# You can filter specific PII categories by passing categories_filter parameter with desired categories.
