import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt the user for an image URL
    url = input("Enter the image URL: ").strip()

    # Directory where images will be stored
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Attempt to fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx/5xx)

        # Try to extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename could be extracted, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path where image will be saved
        filepath = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved as: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch image. Error: {e}")

if __name__ == "__main__":
    fetch_image()
