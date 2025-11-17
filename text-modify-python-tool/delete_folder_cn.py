import os
import re
import win32com.client

# 定义正则表达式模式，用于匹配中文字符
pattern = re.compile("[\u4e00-\u9fa5]+")

# 定义待处理的文件夹路径
folder_path = r"C:\Users\..."

# 定义添加后缀的函数
def add_suffix(filename):
    # 获取文件名和文件扩展名
    name, ext = os.path.splitext(filename)
    # 添加后缀并返回新的文件名
    return name + "+delCN" + ext

# 处理文件夹中的每一个文件
for root, dirs, files in os.walk(folder_path):
    for file in files:
        # 获取文件的绝对路径
        file_path = os.path.join(root, file)
        # 如果文件扩展名为.doc
        if os.path.splitext(file_path)[1] == ".doc":
            # 打开Word应用程序
            word = win32com.client.Dispatch("Word.Application")
            # 打开文档
            doc = word.Documents.Open(file_path)
            # 删除文档中的中文字符
            for para in doc.Paragraphs:
                if pattern.search(para.Range.Text):
                    para.Range.Text = pattern.sub("", para.Range.Text)
            # 关闭文档并保存更改
            doc.SaveAs(add_suffix(file), 0)
            doc.Close()
            # 关闭Word应用程序
            word.Quit()
