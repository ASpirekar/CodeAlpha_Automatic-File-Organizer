import os
import shutil
folder_path="Test_Files"
files=os.listdir(folder_path)
destination_files="JPG_files"
os.makedirs("JPG_files", exist_ok=True)
for file in files:

    if file.lower().endswith((".jpg",".jpeg")):
        source=os.path.join(folder_path,file)
        destination=os.path.join(destination_files,file)
        shutil.move(source,destination)
        print(source)