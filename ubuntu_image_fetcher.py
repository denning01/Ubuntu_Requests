import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """Fetch a single image from a given URL and save it in the Fetched_Images directory."""
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    try:
        # Fetch the image with a timeout
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

        # Basic HTTP header check (precaution)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping {url} — Not an image file (Content-Type: {content_type})")
            return

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"⚠️ Skipping duplicate: {filename}")
            return

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get one or more URLs from the user
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    if not urls:
        print("No URLs provided. Please try again.")
        return

    # Process each URL
    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
