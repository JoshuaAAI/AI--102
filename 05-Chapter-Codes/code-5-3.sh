curl -X POST \
  "https://<your-resource>.cognitiveservices.azure.com/face/v1.0/detect?returnFaceAttributes=blur,exposure,glasses,headPose,occlusion" \
  -H "Ocp-Apim-Subscription-Key: <FACE_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"url":"<IMAGE_URL>"}'
