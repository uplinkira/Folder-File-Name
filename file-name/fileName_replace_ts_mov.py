import os

# 指定文件夹路径
folder_path = r"C:\Users\..."

# 获取文件夹中所有文件
files = os.listdir(folder_path)

# 遍历文件夹中所有文件
for file_name in files:
    # 判断是否为 .ts 文件
    if file_name.endswith(".ts"):
        # 构造新文件名
        new_file_name = os.path.splitext(file_name)[0] + ".mov"
        # 构造文件路径
        old_file_path = os.path.join(folder_path, file_name)
        new_file_path = os.path.join(folder_path, new_file_name)
        # 重命名文件
        os.rename(old_file_path, new_file_path)
        print(f"已将文件 {file_name} 重命名为 {new_file_name}")
