import requests
import os

def download_images(urls, save_path="images/original"):
    os.makedirs(save_path, exist_ok=True)
    downloaded_files = []

    for i, url in enumerate(urls, start=1):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            filename = f"image_{i}.jpg"
            filepath = os.path.join(save_path, filename)

            with open(filepath, "wb") as f:
                f.write(response.content)

            downloaded_files.append(filepath)
            print(f"[✔] Downloaded {filename}")

        except Exception as e:
            print(f"[✖] Failed to download {url}: {e}")

    return downloaded_files
