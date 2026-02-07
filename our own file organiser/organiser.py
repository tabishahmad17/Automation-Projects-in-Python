"""
 Challenge: File Sorter by Type

Goal:
- Scan the current folder (or a user-provided folder)
- Move files into subfolders based on their type:
    - .pdf → PDFs/
    - .jpg, .jpeg, .png → Images/
    - .txt → TextFiles/
    - Others → Others/
- Create folders if they don't exist
- Ignore folders during the move

Teaches: File system operations, automation, file handling with `os` and `shutil`
"""
import os
import shutil

EXTENSION_MAP = {
    "PDFs": [".pdf"],
    "Images": [".png", ".jpeg", ".jpg"],
    "TextFiles": [".txt"]
}

def get_destination_folder(filename):
    ext = os.path.splitext(filename)[1].lower()
    for folder, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return folder
    return "Others"

def sort_files(folder_path):
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        # write a check if file name is "day_01.py" then ignore this file
        if file == "day_01.py":
            continue


        if os.path.isfile(full_path):
            dest_folder = get_destination_folder(file)
            dest_path = os.path.join(folder_path, dest_folder)

            os.makedirs(dest_path, exist_ok=True)

            #move the file
            shutil.move(full_path, os.path.join(dest_path, file))
            print(f"Moved : {file} -> {dest_folder}/")


if __name__ == "__main__":
    folder = input("Enter the folder path or leave blank: ").strip()
    folder = folder or os.getcwd()

    if not os.path.isdir(folder):
        print("Invalid directory")
    else:
        sort_files(folder)
        print("✅ sorting completed")


# =========================================================
# 📂 FILE SORTER BY TYPE — REVISION NOTES
# =========================================================
#
# 🎯 PURPOSE:
# - Scan a folder
# - Detect file types by extension
# - Move files into folders like PDFs/, Images/, TextFiles/
# - Create folders automatically if missing
# - Ignore folders and selected files
#
# ---------------------------------------------------------
# 📦 MODULES USED
# ---------------------------------------------------------
# os     → work with files, folders, paths
# shutil → move files safely between folders
#
# ---------------------------------------------------------
# 🗂 EXTENSION MAP
# ---------------------------------------------------------
# Dictionary format:
#   key   → destination folder name
#   value → list of file extensions
#
# Example:
# EXTENSION_MAP = {
#     "PDFs": [".pdf"],
#     "Images": [".jpg", ".jpeg", ".png"],
#     "TextFiles": [".txt"]
# }
#
# Easy to extend:
# "Videos": [".mp4", ".mkv"]
#
# ---------------------------------------------------------
# 🔍 get_destination_folder(filename)
# ---------------------------------------------------------
# - Extracts file extension using os.path.splitext()
# - Converts extension to lowercase
# - Matches extension with EXTENSION_MAP
# - Returns matching folder name
# - If no match → returns "Others"
#
# ---------------------------------------------------------
# 🔁 sort_files(folder_path)
# ---------------------------------------------------------
# Steps:
# 1. os.listdir() → list all items in folder
# 2. os.path.join() → build full file path
# 3. Ignore specific file:
#       if file == "day_01.py": continue
# 4. os.path.isfile() → skip folders
# 5. Find destination folder
# 6. os.makedirs(..., exist_ok=True) → create folder safely
# 7. shutil.move() → move file
#
# ---------------------------------------------------------
# 🚫 IGNORE RULES
# ---------------------------------------------------------
# ✔ Ignore folders automatically
# ✔ Ignore specific file using `continue`
#
# ---------------------------------------------------------
# ▶ MAIN EXECUTION BLOCK
# ---------------------------------------------------------
# if __name__ == "__main__":
# - Ensures script runs only when executed directly
# - Prevents auto execution when imported
#
# ---------------------------------------------------------
# 📥 USER INPUT
# ---------------------------------------------------------
# - User can enter folder path
# - Blank input → current working directory
#   os.getcwd()
#
# ---------------------------------------------------------
# 🧠 IMPORTANT FUNCTIONS TO REMEMBER
# ---------------------------------------------------------
# os.listdir(path)          → list files/folders
# os.path.isfile(path)      → check if file
# os.path.splitext(file)    → split extension
# os.makedirs(path)         → create folder
# shutil.move(src, dest)    → move file
#
# ---------------------------------------------------------
# ✅ USE CASES
# ---------------------------------------------------------
# - Downloads folder cleanup
# - Desktop organization
# - Automation practice
# - Real-world Python project
#
# LEVEL: Beginner → Intermediate
# =========================================================

