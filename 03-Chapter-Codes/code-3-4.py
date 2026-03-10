# Basic Image Generation with Azure OpenAI
# Required installation: pip install requests pillow azure-identity

import os
import base64
import requests
from io import BytesIO
from PIL import Image
from azure.identity import DefaultAzureCredential

# -- Minimal configuration ---------------------------------------------------
ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/") + "/"
DEPLOYMENT = os.environ["DEPLOYMENT_NAME"]
API_VER = "2025-04-01-preview"

# -- Get an access token via Microsoft Entra ID ------------------------------
token = DefaultAzureCredential().get_token(
    "https://cognitiveservices.azure.com/.default"
).token

# -- Call /images/generations ------------------------------------------------
url = f"{ENDPOINT}openai/deployments/{DEPLOYMENT}/images/generations?api-version={API_VER}"

body = {
    "prompt": "A tranquil seaside town at dawn, warm pastel palette",
    "n": 1,
    "size": "1024x1024",
    "output_format": "png"
}

b64_png = requests.post(
    url,
    headers={"Authorization": f"Bearer {token}"},
    json=body,
    timeout=60
).json()["data"][0]["b64_json"]

# -- Preview the result ------------------------------------------------------
Image.open(BytesIO(base64.b64decode(b64_png))).show()

# Note: This code uses Microsoft Entra ID authentication for secure access.
# Required environment variables:
# - AZURE_OPENAI_ENDPOINT: Your Azure OpenAI resource endpoint (e.g., https://your-resource.openai.azure.com/)
# - DEPLOYMENT_NAME: The name of your DALL-E image generation deployment
# The generated image will open in your default image viewer.
