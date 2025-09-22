import os
import requests
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu image Fetcher")
    print("A tool for collecting images from the web")
def download_image():
    # Prompt for URL
    url = input("Enter the image URL: ").strip()

    # Create directory if not exists
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)

    try:
        # Fetch image with requests
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # 🔹 This will raise HTTPError for bad responses

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # If no filename in URL, generate one
            filename = "downloaded_image.jpg"

        file_path = os.path.join(folder, filename)

        # Save the image in binary mode
        with open(file_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully saved at: {file_path}")
        print(f"✅ Successfully Fetched:{filename}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"❌ Request error occurred: {req_err}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    download_image()