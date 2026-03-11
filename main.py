import os
import shutil

folder_path = "C:/test_folder"

file_types = {
    "images": [".jpg", ".jpeg", ".png", ".gif"],
    "documents": [".pdf", ".docx", ".txt"],
    "videos": [".mp4", ".avi", ".mkv"],
    "audio": [".mp3", ".wav", ".aac"],
    "archives": [".zip", ".rar", ".tar.gz"]
}

for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)
    if os.path.isfile(file_path):
        file_extension = os.path.splitext(file)[1].lower()
        for category, extensions in file_types.items():
            moved = False 
            if file_extension in extensions:
                category_folder = os.path.join(folder_path, category)
                if not os.path.exists(category_folder):
                    os.makedirs(category_folder)
                shutil.move(file_path, os.path.join(category_folder, file))
                moved = True
                break
            if not moved :
                shutil.move(file_path, os.path.join(folder_path, "Others", file))