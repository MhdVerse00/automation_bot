from downloader import download_images
from image_processor import process_images
from reporter import create_report

IMAGE_URLS = [

    "https://picsum.photos/seed/pic1/600/400",
    "https://picsum.photos/seed/pic2/600/400",
    "https://picsum.photos/seed/pic3/600/400"
]

def run_bot():
    downloaded = download_images(IMAGE_URLS)
    processed = process_images(downloaded)
    create_report(downloaded, processed)

    print("\n🚀 Automation completed successfully")

if __name__ == "__main__":
    run_bot()
