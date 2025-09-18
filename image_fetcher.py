import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Asking user for a URL
    url = input("Enter the URL of the image you want to fetch: ")

    try:
        # Send a GET request to fetch the image
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise HTTPError if status code is not 200

        # Create "Fetched_Images" folder if it doesn't exist
        folder_name = "Fetched_Images"
        os.makedirs(folder_name, exist_ok=True)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, create a default one
        if not filename:
            filename = "downloaded_image.jpg"

        file_path = os.path.join(folder_name, filename)

        # Save the image in binary mode
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Image successfully fetched and saved as {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please enter a proper link (starting with http/https).")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect. Please check your internet connection.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

# Run the program
fetch_image()
