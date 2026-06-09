import os
import shutil
from pathlib import Path

# 1. Define the directory you want to clean up (Change this to your actual folder path!)
# Use Path.home() / "Downloads" to safely target your main Downloads folder
TARGET_DIR = Path.home() / "Downloads"

# 2. Map file extensions to their destination folders
EXTENSION_MAP = {
    '.pdf': 'Documents',
    '.docx': 'Documents',
    '.txt': 'Documents',
    '.jpg': 'Images',
    '.jpeg': 'Images',
    '.png': 'Images',
    '.mp3': 'Audio',
    '.wav': 'Audio',
    '.zip': 'Archives',
    '.tar': 'Archives',
}

def organize_folder():
    print(f"Scanning directory: {TARGET_DIR}")
    
    # Ensure the target directory actually exists
    if not TARGET_DIR.exists():
        print("Error: The specified directory does not exist.")
        return

    # Loop through every item in the folder
    for item in TARGET_DIR.iterdir():
        # Skip directories, we only want to move files
        if item.is_dir():
            continue
            
        # Get the file extension in lowercase (e.g., '.pdf')
        file_ext = item.suffix.lower()
        
        # Check if the extension is one we track
        if file_ext in EXTENSION_MAP:
            folder_name = EXTENSION_MAP[file_ext]
            destination_folder = TARGET_DIR / folder_name
            
            # Create the subfolder if it doesn't exist yet
            destination_folder.mkdir(exist_ok=True)
            
            # Move the file safely
            shutil.move(str(item), str(destination_folder / item.name))
            print(f"Moved: {item.name} -> {folder_name}/")

    print("Folder organization complete!")

if __name__ == "__main__":
    organize_folder()