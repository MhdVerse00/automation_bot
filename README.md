🚀 Image Automation Bot

A professional Python script for automating image downloading, processing, and organization, directly inspired by real freelance market needs (Fiverr / ParsKodir).

📌 Real-World Applications

This project exactly represents the type of tasks frequently ordered on freelance platforms:

· Batch downloading images from websites
· Resizing and optimizing images
· Automatic file organization in logical folders
· Generating useful process reports

🏗️ Project Structure

```
automation_bot/
│
├── 📁 images/
│   ├── 📁 original/    # Original downloaded images
│   └── 📁 processed/   # Processed images
│
├── 📄 main.py              # Main executable file
├── 📄 downloader.py        # Image downloader module
├── 📄 image_processor.py   # Image processing module
├── 📄 reporter.py          # Report generation module
├── 📄 requirements.txt     # Project dependencies
└── 📄 README.md           # This file
```

⚙️ Requirements

· Python 3.6 or higher
· Required libraries in requirements.txt

🛠️ Installation & Setup

1. Clone the repository

```bash
git clone https://github.com/yourusername/automation_bot.git
cd automation_bot
```

1. Install dependencies

```bash
pip install -r requirements.txt
```

1. Run the script

```bash
python main.py
```

📖 Usage Guide

Initial Configuration

Edit the image URLs in main.py:

```python
IMAGE_URLS = [
    "https://example.com/image1.jpg",
    "https://example.com/image2.jpg",
    "https://example.com/image3.jpg"
]
```

Running the Full Process

The script automatically performs these steps:

1. ✅ Download images from specified URLs
2. ✅ Resize images to standard dimensions (default: 300×300)
3. ✅ Rename files to consistent format
4. ✅ Save images in organized folders
5. ✅ Generate JSON process report

🧩 Project Modules

1. downloader.py

· Secure image downloading from the internet
· Error and timeout handling
· Automatic saving to appropriate folder

2. image_processor.py

· Image resizing with aspect ratio preservation
· Standardized file renaming
· Support for various image formats

3. reporter.py

· JSON process report generation
· Complete download and processing statistics
· Execution date and time logging

📊 Sample Output

After successful execution:

1. Downloaded images in images/original/
2. Processed images in images/processed/
3. Complete report in report.json:

```json
{
    "date": "2025-01-01 12:30:45.123456",
    "downloaded_files": [
        "images/original/image_1.jpg",
        "images/original/image_2.jpg"
    ],
    "processed_files": [
        "images/processed/processed_image_1.jpg",
        "images/processed/processed_image_2.jpg"
    ],
    "total_downloaded": 2,
    "total_processed": 2
}
```

🔧 Customization

Changing Image Sizes

In main.py:

```python
# Change to desired dimensions
processed = process_images(downloaded, size=(800, 600))
```

Changing File Names

In image_processor.py:

```python
# Custom naming pattern
new_name = f"myphoto_{os.path.basename(file)}"
```

🐛 Troubleshooting

Issue Solution
Connection error Check network connection and URLs
Images not downloading Verify link availability
Image processing error Check input image formats
Folder access denied Check directory permissions

🤝 Contribution

Your contributions are welcome! Please:

1. Fork the project
2. Create a new branch
3. Commit your changes
4. Submit a pull request

📄 License

This project is released under the MIT License.

📞 Support

For bug reports or feature suggestions:

· Create an Issue on GitHub
· username: MhdVesre00
---

⭐ If you found this project useful, please give it a star on GitHub!
