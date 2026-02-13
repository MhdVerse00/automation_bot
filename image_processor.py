from PIL import Image
import os

def process_images(files, output_path="images/processed", size=(300, 300)):
    os.makedirs(output_path, exist_ok=True)
    processed_files = []

    for file in files:
        try:
            img = Image.open(file)
            img = img.resize(size)

            new_name = f"processed_{os.path.basename(file)}"
            new_path = os.path.join(output_path, new_name)

            img.save(new_path)
            processed_files.append(new_path)

            print(f"[✔] Processed {new_name}")

        except Exception as e:
            print(f"[✖] Error processing {file}: {e}")

    return processed_files
