import os

def get_all_filenames(folder_path, include_extension=True):
    filenames = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if include_extension:
                filenames.append(file)
            else:
                filename_without_extension = os.path.splitext(file)[0]
                filenames.append(filename_without_extension)
    return filenames

folder_path = r"C:\Users\..."
# 文件夹路径
include_extension = False  # 是否包含文件后缀，设置为False则不包含

filenames = get_all_filenames(folder_path, include_extension)

output_file_path = os.path.join(folder_path, "0name.txt")

with open(output_file_path, "w", encoding='utf-8') as file:
    for filename in filenames:
        file.write(filename + "\n")
        print(filename)

#由于使用默认的 'gbk' 编码尝试写入包含非法多字节序列的字符到文件中导致问题。将文件的编码设置为 'utf-8'，它可以处理更广泛的字符范围。在打开文件时，可以指定 encoding='utf-8' 参数。在 open 函数中添加 encoding='utf-8' 参数，将文件的编码设置为 'utf-8'。这样，就可以正确地写入包含非法多字节序列的字符到文件中。

# folder_path = r"O:\AnakiOD\YAKI_Music\CloudMusic\04+XR纯音乐慢-Mixed Reality"  文件夹路径 请注意，folder_path的前面加上了r前缀，这是为了将其视为原始字符串，以避免处理反斜杠的转义字符。脚本将获取文件夹内的所有文件名，并将每个文件名写入名为filenames.txt的文本文件中，同时在控制台打印出每个文件名。

# 在这个版本的脚本中，我添加了一个名为include_extension的布尔参数，默认为True。如果设置为True，则文件名将包含文件后缀；如果设置为False，则文件名将不包含文件后缀。

# 请确保folder_path为实际的文件夹路径，并根据需要设置include_extension。脚本将在指定的文件夹路径内创建名为filenames.txt的文本文件，并将文件名列表保存其中。同时，它还会在控制台打印出每个文件名（根据include_extension的值进行相应的格式化）。

# 在这个版本的脚本中，我使用os.path.join函数将文件名的保存路径设置为位于folder_path内的filenames.txt。这样，新的文件将被保存在指定的文件夹路径内。

# 注意：如果文件夹中包含子文件夹，脚本将递归地遍历所有子文件夹并获取其内的文件名。