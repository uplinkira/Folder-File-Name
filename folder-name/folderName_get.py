import os

# Define a function to get a list of folders in a directory
# 定义一个函数，用于获取目录中的文件夹列表
def get_folders_in_directory(directory, include_subfolders=True):
    folder_list = []
    
    # Use os.walk to traverse the directory and its subdirectories
    # 使用 os.walk 遍历目录及其子目录
    for root, dirs, files in os.walk(directory):
        # If include_subfolders is True, add all subfolders to the list
        # 如果 include_subfolders 为 True，则将所有子文件夹添加到列表中
        if include_subfolders:
            folder_list.extend(dirs)
        else:
            # If include_subfolders is False, only add folders directly under the directory
            # 如果 include_subfolders 为 False，则只添加直接位于目录下的文件夹
            if root == directory:
                folder_list.extend(dirs)
        
        # If subfolders are not needed, exit the loop
        # 如果不需要获取子文件夹，则退出循环
        if not include_subfolders and root != directory:
            break
    
    return folder_list

# Input the directory path to get folders from
# 输入要获取文件夹的目录路径
# directory_path = '/path/to/your/directory'
directory_path = 'E:\OneDrive - xrhub\yCoreV\BaseBio\K+Basis'

# Set whether to include subfolders
# 设置是否包含子文件夹
# include_subfolders = True
include_subfolders = False

# Call the function to get the list of folders
# 调用函数获取文件夹列表
folders = get_folders_in_directory(directory_path, include_subfolders)

if folders:
    print("Folder list:")
    for folder in folders:
        print(folder)
else:
    print("There are no folders in the directory.")
