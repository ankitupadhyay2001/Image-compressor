from PIL import Image
import os
from multiprocessing import Pool, cpu_count
from tqdm import tqdm

# Main input folder
INPUT_DIR = "games"
# Output folder
OUTPUT_DIR = "compressed_games"
LOG_FILE = "logs/errors.txt"
PROGRESS_FILE = "progress.txt"
TARGET_KB = 500

# Create necessary folders
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs("logs", exist_ok=True)

# Resume support
processed = set()
if os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "r") as f:
        processed = set(f.read().splitlines())

def compress_image(input_path):
    try:
        rel_path = os.path.relpath(input_path, INPUT_DIR)
        output_path = os.path.join(OUTPUT_DIR, os.path.splitext(rel_path)[0] + ".jpg")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        if rel_path in processed:
            return "skipped"

        img = Image.open(input_path).convert("RGB")

        max_width = 1280
        if img.width > max_width:
            ratio = max_width / img.width
            img = img.resize((int(img.width * ratio), int(img.height * ratio)))

        quality = 90
        while quality > 10:
            img.save(output_path, "JPEG", quality=quality, optimize=True)
            size_kb = os.path.getsize(output_path) / 1024
            if size_kb <= TARGET_KB:
                break
            quality -= 5

        with open(PROGRESS_FILE, "a") as f:
            f.write(rel_path + "\n")

        return "done"

    except Exception as e:
        with open(LOG_FILE, "a") as log:
            log.write(f"{input_path} -> {str(e)}\n")
        return "error"

def main():
    files = []

    for root, dirs, filenames in os.walk(INPUT_DIR):
        for f in filenames:
            if f.lower().endswith((".png", ".jpg", ".jpeg")):
                files.append(os.path.join(root, f))

    print(f"Total images found: {len(files)}")
    print(f"Using {cpu_count()} CPU cores")

    with Pool(cpu_count()) as pool:
        list(tqdm(pool.imap(compress_image, files), total=len(files)))

    print("✅ All images processed!")

if __name__ == "__main__":
    main()