# Required installation: pip install azure-cognitiveservices-vision-customvision msrest

from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from azure.cognitiveservices.vision.customvision.training.models import ImageFileCreateEntry, Region
from msrest.authentication import ApiKeyCredentials
import time

# Replace with your Custom Vision keys and project details
ENDPOINT = "https://<your-endpoint>.cognitiveservices.azure.com/"
TRAINING_KEY = "<your-training-key>"
PROJECT_ID = "<your-project-id>"

trainer = CustomVisionTrainingClient(
    ENDPOINT,
    ApiKeyCredentials(in_headers={"Training-key": TRAINING_KEY}),
)

# Example: upload one image with bounding boxes for Grogu and MSBuild
with open("training_images/scene1.jpg", "rb") as image_contents:
    entry = ImageFileCreateEntry(
        name="scene1.jpg",
        contents=image_contents.read(),
        regions=[
            Region(
                tag_id="<grogu-tag-id>",
                left=0.10,
                top=0.18,
                width=0.28,
                height=0.40,
            ),
            Region(
                tag_id="<msbuild-tag-id>",
                left=0.55,
                top=0.25,
                width=0.22,
                height=0.30,
            ),
        ],
    )
    trainer.create_images_from_files(PROJECT_ID, [entry])

# Train the project
iteration = trainer.train_project(PROJECT_ID)

while iteration.status != "Completed":
    time.sleep(10)
    iteration = trainer.get_iteration(PROJECT_ID, iteration.id)

# Publish the iteration
PUBLISHED_NAME = "prod-v1"
trainer.publish_iteration(PROJECT_ID, iteration.id, PUBLISHED_NAME, prediction_resource_id=None)

print(f"Iteration {iteration.id} trained and published as '{PUBLISHED_NAME}'")

# Note: This example demonstrates object detection training with Custom Vision using bounding box annotations.
# Unlike classification, object detection requires specifying regions (bounding boxes) for each object in the image.
# Bounding box coordinates are normalized (0.0 to 1.0): left, top, width, height relative to image dimensions.
# Required setup:
# - Replace ENDPOINT, TRAINING_KEY, and PROJECT_ID with your actual Custom Vision resource details
# - Replace <grogu-tag-id> and <msbuild-tag-id> with actual tag IDs from your project (create tags first)
# - Prepare labeled images in the training_images directory
# After publishing, the model can be used for object detection predictions via the prediction API.
