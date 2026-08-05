#desktop cleaner
import os
import shutil

# Desktop path
desktop = os.path.join(os.path.expanduser("~"), "Desktop")

# File type categories
folders = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js"]
}

# Create folders if they don't exist
for folder in folders:
    os.makedirs(os.path.join(desktop, folder), exist_ok=True)

# Organize files
for file in os.listdir(desktop):
    file_path = os.path.join(desktop, file)

    if os.path.isfile(file_path):
        _, extension = os.path.splitext(file)

        moved = False
        for folder, extensions in folders.items():
            if extension.lower() in extensions:
                shutil.move(file_path, os.path.join(desktop, folder, file))
                print(f"Moved: {file} -> {folder}")
                moved = True
                break

        if not moved:
            other = os.path.join(desktop, "Others")
            os.makedirs(other, exist_ok=True)
            shutil.move(file_path, os.path.join(other, file))
            print(f"Moved: {file} -> Others")

print("Desktop cleaned successfully!")
