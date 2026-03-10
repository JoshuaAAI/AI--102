# Required installation: pip install azure-cognitiveservices-vision-customvision msrest

from azure.cognitiveservices.vision.customvision.training import CustomVisionTrainingClient
from azure.cognitiveservices.vision.customvision.prediction import CustomVisionPredictionClient
from msrest.authentication import ApiKeyCredentials
import time

# Replace with your own keys and endpoint
ENDPOINT = "https://<your-custom-vision-endpoint>.cognitiveservices.azure.com/"
training_key = "<your-training-key>"
prediction_key = "<your-prediction-key>"
project_name = "FruitClassifier"

# Authenticate with the training API
training_credentials = ApiKeyCredentials(in_headers={"Training-key": training_key})
trainer = CustomVisionTrainingClient(ENDPOINT, training_credentials)

# Create a new classification project
project = trainer.create_project(project_name, domain_id=None)

# Define tags
goku_tag = trainer.create_tag(project.id, "Goku")
piccolo_tag = trainer.create_tag(project.id, "Piccolo")
goku_super_tag = trainer.create_tag(project.id, "Goku-Super Saiyan")


def upload_image(tag, filepath: str) -> None:
    with open(filepath, "rb") as image_contents:
        trainer.create_images_from_data(project.id, image_contents, [tag.id])


# Upload images with labels
upload_image(goku_tag, "goku1.jpg")
upload_image(goku_tag, "goku2.jpg")
upload_image(piccolo_tag, "piccolo1.jpg")
upload_image(goku_super_tag, "goku-supersaiyan1.jpg")

# Train the model
iteration = trainer.train_project(project.id)

while iteration.status != "Completed":
    iteration = trainer.get_iteration(project.id, iteration.id)
    time.sleep(10)

print(f"Training complete. Iteration: {iteration.id}")

# Note: This example demonstrates creating and training a custom image classification model using Azure Custom Vision.
# Required setup:
# - Replace ENDPOINT with your Custom Vision resource endpoint
# - Replace training_key and prediction_key with your actual API keys from Azure portal
# - Prepare labeled images in the same directory (goku1.jpg, goku2.jpg, piccolo1.jpg, goku-supersaiyan1.jpg)
# The model learns to classify images into the defined categories (tags).
# After training completes, the model can be published and used for predictions via the prediction API.
