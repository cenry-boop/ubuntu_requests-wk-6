import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # 🌍 Prompt user for the image URL
    url = input("Enter the image URL: ").strip()

    # 📂 Create directory for fetched images
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # 🔗 Connect to the global web community
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Check for HTTP errors

        # 🏷 Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename in URL
            filename = f"image_{uuid.uuid4().hex}.jpg"

        filepath = os.path.join(folder, filename)

        # 💾 Save image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image fetched and saved as: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠️ Could not fetch image. Respectfully handling error: {e}")

if __name__ == "__main__":
    fetch_image()
