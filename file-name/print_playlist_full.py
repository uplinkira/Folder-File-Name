import os

def get_all_filenames(folder_path):
    filenames = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            filenames.append(file)
    return filenames

folder_path = r"C:\Users\..."  # 文件夹路径

filenames = get_all_filenames(folder_path)

output_file_path = os.path.join(folder_path, "filenames.txt")

with open(output_file_path, "w") as file:
    for filename in filenames:
        file.write(filename + "\n")
        print(filename)
