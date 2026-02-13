import json
from datetime import datetime

def create_report(downloaded, processed, filename="report.json"):
    report = {
        "date": str(datetime.now()),
        "downloaded_files": downloaded,
        "processed_files": processed,
        "total_downloaded": len(downloaded),
        "total_processed": len(processed)
    }

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    print(f"[✔] Report saved as {filename}")
