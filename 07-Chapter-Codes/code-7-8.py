# Azure AI Document Intelligence - Advanced Output Options
# This example demonstrates:
# 1. Creating searchable PDFs from scanned documents
# 2. Extracting figures/images from documents

# Installation:
# pip install azure-ai-documentintelligence

# Note: Requires DocumentIntelligenceClient to be initialized (see previous examples)
# client = DocumentIntelligenceClient(endpoint, AzureKeyCredential(key))

from azure.ai.documentintelligence.models import AnalyzeOutputOption

### Example 1: Create Searchable PDF from Scanned Document
# Takes a scanned PDF and adds an OCR text layer, making it searchable
with open("scan.pdf", "rb") as f:
    poller = client.begin_analyze_document(
        "prebuilt-read",                        # OCR model for text extraction
        body=f,
        output=[AnalyzeOutputOption.PDF]        # Request PDF output with text layer
    )

result = poller.result()

# Download the searchable PDF
pdf_stream = client.get_analyze_result_pdf(
    model_id=result.model_id,
    result_id=poller.details["operation_id"]
)

# Save the searchable PDF to disk
with open("scan_searchable.pdf", "wb") as f:
    for chunk in pdf_stream:
        f.write(chunk)

### Example 2: Extract Figures/Images from Document
# Detects and extracts all figures, charts, and images from a document
with open("paper.pdf", "rb") as f:
    p2 = client.begin_analyze_document(
        "prebuilt-layout",                       # Layout model detects figures
        body=f,
        output=[AnalyzeOutputOption.FIGURES]     # Request figure extraction
    )

r2 = p2.result()

# Download each detected figure as a PNG image
for fig in (r2.figures or []):
    stream = client.get_analyze_result_figure(
        model_id=r2.model_id,
        result_id=p2.details["operation_id"],
        figure_id=fig.id                         # Unique ID for each figure
    )
    # Save figure to disk
    with open(f"{fig.id}.png", "wb") as f:
        for chunk in stream:
            f.write(chunk)

# Use cases:
# - Convert scanned documents to searchable PDFs
# - Extract charts and diagrams from research papers
# - Archive figures from technical documents
