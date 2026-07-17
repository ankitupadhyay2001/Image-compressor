# Image Compressor

A small Python utility that compresses images found in the `games/` folders and writes compressed output to `compressed_games/`. It also records progress to `progress.txt` and stores runtime logs in `logs/`.

## Project structure

- `compressor.py` — main script to run the compressor
- `games/` — source folders with images to compress
- `compressed_games/` — output folders created by the script
- `progress.txt` — simple progress tracking file
- `logs/` — runtime logs

## Requirements

- Python 3.8+
- Any Python imaging libraries the script uses (check `compressor.py` for imports)

## Quick start

1. Ensure Python 3 is installed.
2. From the project root, run:

```bash
python3 compressor.py
```

The script will process images under `games/` and place compressed versions under `compressed_games/` while updating `progress.txt` and writing logs to `logs/`.

## Notes

- Inspect `compressor.py` for configuration or CLI flags it might accept (e.g., quality, target folder). Adjust or extend the README if you add command-line options.
- If you want, I can add a `requirements.txt`, example input images, or usage examples.

---

If you'd like a more detailed README (badges, license, contribution guide, or examples), tell me which sections to add.
