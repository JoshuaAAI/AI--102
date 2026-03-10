# Required installation: pip install azure-ai-projects azure-ai-inference azure-identity

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
import base64
import mimetypes
from pathlib import Path

# ---------- 1. Helper: convert local image to Data URI ----------
def to_data_uri(image_path: str) -> str:
    mime_type, _ = mimetypes.guess_type(image_path)
    encoded = base64.b64encode(Path(image_path).read_bytes()).decode()
    return f"data:{mime_type};base64,{encoded}"

# ---------- 2. Create the project client ----------
project = AIProjectClient.from_connection_string(
    conn_str="PASTE_YOUR_CONNECTION_STRING_HERE",
    credential=DefaultAzureCredential(),  # or AzureKeyCredential("YOUR_KEY")
)

# ---------- 3. Get a ready-to-use ChatCompletionsClient ----------
chat_client = project.inference.get_chat_completions_client()

# Optionally specify a connection name:
# chat_client = project.inference.get_chat_completions_client(connection_name="my-connection")

# ---------- 4. Build the multimodal request ----------
response = chat_client.complete(
    model="gpt-4o",  # must match your deployment name
    messages=[
        {
            "role": "system",
            "content": "You are an expert image analyst."
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What is shown in this picture?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": to_data_uri("sample.jpg"),  # could also be a public HTTPS URL
                        "detail": "high"  # low | high | auto
                    }
                }
            ]
        }
    ],
    max_tokens=256  # prevent overly long responses
)

print(response.choices[0].message.content)

# Note: This example demonstrates multimodal chat with vision capabilities.
# Replace "PASTE_YOUR_CONNECTION_STRING_HERE" with your Azure AI Foundry project connection string.
# The image can be provided as:
# - A local file path (converted to data URI using the helper function)
# - A public HTTPS URL
# Required files:
# - sample.jpg: An image file in the same directory (or provide a different path/URL)
# The "detail" parameter controls image processing: "low" (faster), "high" (more detailed), or "auto"
