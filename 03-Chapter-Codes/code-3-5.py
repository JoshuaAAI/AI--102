# Basic Image Editing with Azure OpenAI (Ghibli style)
# Required installation: pip install requests pillow azure-identity

import os
import base64
import requests
from io import BytesIO
from PIL import Image
from azure.identity import DefaultAzureCredential

ENDPOINT = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/") + "/"
DEPLOYMENT = os.environ["DEPLOYMENT_NAME"]
API_VER = "2025-04-01-preview"

token = DefaultAzureCredential().get_token(
    "https://cognitiveservices.azure.com/.default"
).token

# -- Call /images/edits with multipart/form-data -----------------------------
url = f"{ENDPOINT}openai/deployments/{DEPLOYMENT}/images/edits?api-version={API_VER}"

with open("input.png", "rb") as img_file:  # ≤ 20 MB, PNG/JPG
    resp = requests.post(
        url,
        headers={"Authorization": f"Bearer {token}"},
        files={
            "image": ("input.png", img_file, "image/png"),
            # Optional mask example:
            # "mask": ("mask.png", open("mask.png", "rb"), "image/png"),
        },
        data={
            "prompt": (
                "Add a whimsical flying cat hovering above the rooftops, "
                "Ghibli style"
            ),
            "model": "gpt-image-1",  # DALL·E 3 supports generation only
            "size": "1024x1024",
            "n": 1,
            "quality": "high",
        },
        timeout=60,
    )

b64_edit = resp.json()["data"][0]["b64_json"]
Image.open(BytesIO(base64.b64decode(b64_edit))).show()

# Note: Image editing requires an input image file (input.png) in the same directory.
# The image must be ≤ 20 MB and in PNG or JPG format.
# Optionally, provide a mask image to specify which areas to edit.
# Required environment variables:
# - AZURE_OPENAI_ENDPOINT: Your Azure OpenAI resource endpoint
# - DEPLOYMENT_NAME: The name of your gpt-image-1 deployment (DALL·E 3 doesn't support editing)
# The edited image will open in your default image viewer.
