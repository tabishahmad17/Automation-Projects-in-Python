"""
Challenge: Batch Rename Files in a Folder

Goal:
- Scan all files in a selected folder
- Rename them with a consistent pattern:
    e.g., "image_1.jpg", "image_2.jpg", ...
- Ask the user for:
    - A base name (e.g., "image")
    - A file extension to filter (e.g., ".jpg")
- Preview before renaming
- Optional: allow undo (save original names in a file)

Teaches: File iteration, string formatting, renaming, user input
"""
import os

def batch_rename(folder, base_name, extension):
    files = [f for f in os.listdir(folder) if f.lower().endswith(extension.lower())]
    files.sort() # this will not do much only if the files are named in a way that sorting them alphabetically makes sense, but it can help ensure a consistent order when renaming.

    if not files:
        print("NO files found in dir")
        return
    
    for i, file in enumerate(files, start=1):
        new_name = f"{base_name}_{i}{extension}"
        print(f"{file} => {new_name}")
    confirm = input("Press (y) to confirm or (n) to reject").strip().lower()

    if confirm != 'y':
        print("Cancel")
        return
    
    for i, file in enumerate(files, start=1):
        src = os.path.join(folder, file)
        new_name = f"{base_name}_{i}{extension}"
        dest = os.path.join(folder, new_name)
        os.rename(src, dest)
    print(f"Renamed {len(files)} files successfully")

if __name__ == "__main__":
    folder = input("Enter folder path or leave blank for current folder: ").strip() or os.getcwd()

    if not os.path.isdir(folder):
        print("Invalid folder")
    else:
        base_name = input("Enter base name for files: ").strip()
        extension = input("Enter extension name for files: ").strip()

        batch_rename(folder, base_name, extension)
# =========================================================
# 🧾 BATCH FILE RENAME AUTOMATION — REVISION NOTES
# =========================================================
#
# 🎯 PURPOSE:
# - Rename multiple files automatically
# - Use a common base name + numbering
# - Rename only specific file extensions
#
# ---------------------------------------------------------
# 📦 MODULE USED
# ---------------------------------------------------------
# os → file & folder operations
#
# ---------------------------------------------------------
# 🧠 MAIN LOGIC
# ---------------------------------------------------------
# 1. Read files from folder using os.listdir()
# 2. Filter files by extension using endswith()
# 3. Sort files alphabetically
# 4. Preview new names (dry run)
# 5. Ask user confirmation
# 6. Rename files using os.rename()
#
# ---------------------------------------------------------
# 🔍 FILE FILTERING
# ---------------------------------------------------------
# f.lower().endswith(extension.lower())
# → Case-insensitive extension matching
#
# ---------------------------------------------------------
# 🔢 ENUMERATE
# ---------------------------------------------------------
# enumerate(files, start=1)
# → Adds numbering to filenames
#
# Example:
# image_1.jpg
# image_2.jpg
#
# ---------------------------------------------------------
# 🧪 SAFETY CHECKS
# ---------------------------------------------------------
# ✔ Empty folder check
# ✔ Folder existence check
# ✔ User confirmation before rename
#
# ---------------------------------------------------------
# 📁 PATH HANDLING
# ---------------------------------------------------------
# os.path.join() → safe path creation
#
# ---------------------------------------------------------
# ▶ MAIN BLOCK
# ---------------------------------------------------------
# if __name__ == "__main__":
# → Runs code only when script is executed directly
#
# ---------------------------------------------------------
# 🛠 FUNCTIONS USED
# ---------------------------------------------------------
# os.listdir()
# os.path.isdir()
# os.path.join()
# os.rename()
#
# ---------------------------------------------------------
# ✅ USE CASES
# ---------------------------------------------------------
# - Rename images
# - Rename documents
# - Organize project files
#
# LEVEL: Beginner → Intermediate Automation Project
# =========================================================
#import os

#image_path = r"C:\Users\tabis\Downloads\image_1.png"
#os.startfile(image_path)  this code will open the image in the default image viewer on your system. You can replace the path with the actual path to your image file.
