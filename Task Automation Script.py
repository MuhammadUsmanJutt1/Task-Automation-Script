import os
import shutil

def move_jpg_files():
    source_folder = input("Enter the source folder path: ")
    destination_folder = input("Enter the destination folder path: ")

    if not os.path.exists(source_folder):
        print("Source folder does not exist.")
        return
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    files_moved = 0
    for file in os.listdir(source_folder):
        if file.endswith(".jpg"):
            shutil.move(os.path.join(source_folder, file), destination_folder)
            files_moved += 1

    print(f"Total {files_moved} .jpg files moved to {destination_folder}")

move_jpg_files()
