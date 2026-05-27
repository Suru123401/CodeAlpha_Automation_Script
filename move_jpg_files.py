import os
import shutil

# Source folder
source_folder = "source_images"

# Destination folder
destination_folder = "moved_images"

# Destination folder create karega agar nahi hai
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# JPG files move karega
for file_name in os.listdir(source_folder):

    if file_name.endswith(".jpg"):

        source_path = os.path.join(source_folder, file_name)

        destination_path = os.path.join(destination_folder, file_name)

        shutil.move(source_path, destination_path)

        print(f"Moved: {file_name}")

print("All JPG files moved successfully!")