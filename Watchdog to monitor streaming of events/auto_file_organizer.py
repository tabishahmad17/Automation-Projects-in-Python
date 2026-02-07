"""
 Challenge: Auto File Organizer with Watchdog

Goal:
- Monitor a folder (e.g., Downloads/Desktop)
- When a new file is added:
    - Move PDFs to /PDFs
    - Move Images to /Images
    - Move ZIP files to /Archives
    - Everything else goes to /Others

Teaches: Folder monitoring, real-time automation, event-driven design
Tools: watchdog, shutil, os
"""

import os
import shutil
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

WATCH_FOLDER = os.path.expanduser("~/Downloads")

FILE_DESTS = {
    '.pdf': 'PDFs',
    '.jpg': 'Images',
    '.png': 'Images',
}


class FileMoverHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        filepath = event.src_path
        ext = os.path.splitext(filepath)[1].lower()

        dest_folder = FILE_DESTS.get(ext, 'Others')
        full_dest = os.path.join(WATCH_FOLDER, dest_folder)
        os.makedirs(full_dest, exist_ok=True)
        move_to = os.path.join(full_dest, os.path.basename(filepath))
        try:
            shutil.move(filepath, move_to)
            # print message
        except:
            print("Failed to move")
    
if __name__ == "__main__":
    print(f"Watching folder: {WATCH_FOLDER}")
    event_handler = FileMoverHandler()
    observer = Observer()
    observer.schedule(event_handler, path=WATCH_FOLDER, recursive=False)
    observer.start()

    try:
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

# =========================================================
# 👀 AUTO FILE ORGANIZER (WATCHDOG) — REVISION NOTES
# =========================================================
#
# 🎯 PURPOSE:
# - Monitor a folder in real time
# - Automatically organize new files
#
# ---------------------------------------------------------
# 📦 MODULES USED
# ---------------------------------------------------------
# os        → path & extension handling
# shutil   → moving files
# watchdog → folder monitoring (event-based)
#
# ---------------------------------------------------------
# 🔥 KEY CONCEPT
# ---------------------------------------------------------
# Event-driven automation:
# - Code runs automatically when an event occurs
# - No manual execution needed after start
#
# ---------------------------------------------------------
# 👀 WATCH FOLDER
# ---------------------------------------------------------
# WATCH_FOLDER = os.path.expanduser("~/Downloads")
# → Expands to user's Downloads directory
#
# ---------------------------------------------------------
# 🗂 FILE DESTINATION RULES
# ---------------------------------------------------------
# FILE_DESTS = {
#     '.pdf': 'PDFs',
#     '.jpg': 'Images',
#     '.png': 'Images'
# }
#
# Extension not found → Others folder
#
# ---------------------------------------------------------
# 🧠 FileMoverHandler CLASS
# ---------------------------------------------------------
# Inherits FileSystemEventHandler
# Handles file system events
#
# ---------------------------------------------------------
# on_created(event)
# ---------------------------------------------------------
# - Triggered when a new file/folder is created
# - Ignore directories
# - Extract extension
# - Decide destination
# - Create folder if needed
# - Move file
#
# ---------------------------------------------------------
# 🛠 FUNCTIONS USED
# ---------------------------------------------------------
# os.path.splitext()
# os.path.join()
# os.makedirs()
# shutil.move()
#
# ---------------------------------------------------------
# 👁 OBSERVER
# ---------------------------------------------------------
# Observer watches folder in background
# observer.start() → begin monitoring
#
# ---------------------------------------------------------
# ⏳ INFINITE LOOP
# ---------------------------------------------------------
# Keeps script running continuously
# Ctrl + C → stop watcher
#
# ---------------------------------------------------------
# ✅ USE CASES
# ---------------------------------------------------------
# - Downloads auto cleaner
# - Desktop organizer
# - Real-time file management
#
# LEVEL: Intermediate → Advanced Automation
# =========================================================
