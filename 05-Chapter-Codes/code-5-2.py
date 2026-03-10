# Required installation: pip install azure-ai-vision-imageanalysis

import os

from azure.core.credentials import AzureKeyCredential
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures

# Read environment variables for the Azure AI Vision resource
endpoint = os.environ["VISION_ENDPOINT"]
key = os.environ["VISION_KEY"]

# Create client
client = ImageAnalysisClient(endpoint=endpoint, credential=AzureKeyCredential(key))

# Select visual features
features = [
    VisualFeatures.TAGS,
    VisualFeatures.OBJECTS,
    VisualFeatures.READ,
    VisualFeatures.CAPTION,
    VisualFeatures.DENSE_CAPTIONS,
    VisualFeatures.SMART_CROPS,
    VisualFeatures.PEOPLE,
]

# Analyze image from public URL
result = client.analyze_from_url(
    image_url="https://raw.githubusercontent.com/ppiova/Azure-ComputerVision-BackgroundRemoval/main/Images/RiseoftheResistance.jpg",
    visual_features=features,
    language="en",
    gender_neutral_caption=True,
    model_version="latest",
)

# Print main caption
print("Caption:", result["captionResult"]["text"])

# Print tags
for t in result["tagsResult"]["values"]:
    print("Tag:", t["name"], t["confidence"])

# Print dense captions
print("\nDense Captions:")
for dc in result["denseCaptionsResult"]["values"]:
    print(
        f"- '{dc['text']}' (confidence: {dc['confidence']}, "
        f"bounding box: {dc['boundingBox']})"
    )

# Note: This example demonstrates Azure AI Vision Image Analysis with multiple visual features.
# The analysis includes tags, objects, OCR text (READ), captions, dense captions, smart crops, and people detection.
# You can analyze images from a public URL or from local files using analyze() method.
# Required environment variables:
# - VISION_ENDPOINT: Your Azure AI Vision resource endpoint (e.g., https://your-resource.cognitiveservices.azure.com/)
# - VISION_KEY: Your Azure AI Vision resource API key
