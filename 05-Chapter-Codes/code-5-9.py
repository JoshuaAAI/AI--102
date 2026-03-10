# Required installation: pip install requests

import requests
import urllib.parse
import time

region = "trial"             # e.g., 'westus2'
account_id = "<your-account-id>"
api_key = "<your-dev-portal-key>"
video_url = "<https-or-sas-url>"
name = "Quarterly Update"

session = requests.Session()

# 1) Get access token
r = session.get(
    f"https://api.videoindexer.ai/Auth/{region}/Accounts/{account_id}/AccessToken",
    params={"allowEdit": "true"},
    headers={"Ocp-Apim-Subscription-Key": api_key},
    timeout=30,
)
r.raise_for_status()
token = r.text.strip('"')

# 2) Upload
qs = {
    "name": name,
    "videoUrl": video_url,
    "privacy": "Private",
    "indexingPreset": "Default",
    "streamingPreset": "None",
}
u = f"https://api.videoindexer.ai/{region}/Accounts/{account_id}/Videos"
u = f"{u}?{urllib.parse.urlencode(qs, safe='')}"

r = session.post(u, headers={"Authorization": f"Bearer {token}"}, timeout=60)
r.raise_for_status()
video = r.json()
video_id = video["id"]

# 3) Poll (or rely on callbackUrl)
state = video.get("state")
while state not in ("Processed", "Failed"):
    time.sleep(10)
    r = session.get(
        f"https://api.videoindexer.ai/{region}/Accounts/{account_id}/Videos/{video_id}/Index",
        headers={"Authorization": f"Bearer {token}"},
        timeout=30,
    )
    r.raise_for_status()
    idx = r.json()
    state = idx.get("state")

print(f"Video {video_id} is {state}")

# Note: This example demonstrates uploading and monitoring video indexing with Azure Video Indexer.
# The process includes three steps:
# 1. Obtain an access token using your API key
# 2. Upload the video and receive a video ID
# 3. Poll the indexing status until it's "Processed" or "Failed"
# Replace placeholders:
# - <your-account-id>: Your Video Indexer account ID from Azure portal
# - <your-dev-portal-key>: Your API key from the Video Indexer developer portal
# - <https-or-sas-url>: Public HTTPS URL or SAS URL to your video file
# Alternative to polling: Use callbackUrl parameter to receive a webhook notification when indexing completes.
