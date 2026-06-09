# CleanDir - Automated File Organizer

A lightweight, zero-dependency Python script designed to clean up messy directories (like your Downloads folder) by automatically sorting files into categorized subfolders based on their extensions.

## Features
* Detects common file extensions (`.pdf`, `.png`, `.zip`, etc.).
* Dynamically creates folders (`Images`, `Documents`, `Audio`) only when needed.
* Uses built-in Python libraries (`pathlib`, `shutil`) so no external installations are required.

## How to Use
1. Clone this repository to your local machine.
2. Open `organizer.py` and modify the `TARGET_DIR` variable if you want to target a folder other than your default `Downloads`.
3. Run the script using your terminal:
   ```bash
   python organizer.py