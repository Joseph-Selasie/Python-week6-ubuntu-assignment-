import os
import requests

def fetch_image(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors

        # Create directory for fetched images if it doesn't exist
        os.makedirs('images/Fetched_Images', exist_ok=True)

        # Extract filename from URL
        filename = os.path.join('images/Fetched_Images', url.split('/')[-1])

        # Save the image
        with open(filename, 'wb') as file:
            file.write(response.content)

        print(f"Image downloaded and saved as: {filename}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An error occurred: {err}")

if __name__ == "__main__":
    url = input("Enter the image URL: ")
    fetch_image(url)