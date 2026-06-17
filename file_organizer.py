# Simple File Organizer in Python
# Features:
# - Sort files by extension
# - Create folders automatically
# Skills Used:
# - OS Module
# - File Handling

import os

folder_path = "files"

# Get all files from folder
files = os.listdir(folder_path)

for file in files:
    if os.path.isfile(os.path.join(folder_path, file)):

        # Get file extension
        extension = file.split(".")[-1]

        # Create folder for extension if not exists
        folder_name = os.path.join(folder_path, extension)

        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        # Move file into folder
        os.rename(
            os.path.join(folder_path, file),
            os.path.join(folder_name, file)
        )

print("✅ Files organized successfully!")
