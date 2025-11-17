# 获取文件夹下所有文件，包含子文件夹
import os
path = "C:\Users\..."
file_list_2D = []
file_list_pre = os.listdir(path)  # 获取当前文件夹下的文件夹名
print(file_list_pre)

# 依次打开子文件夹，获取子文件夹的文件名。这将是一个二维列表
 for i in file_list_pre:
    all_list = os.listdir(path + i)
    file_list_2D.append(all_list)
    print(file_list_2D)

#二维列表转一维
all_file = sum(file_list_2D, [])
print(all_file)

for file in all_file:
    print(file)
for file in all_file: #遍历所有文件
    Olddir=os.path.join(path_,file) #原来的文件路径
    # if os.path.isdir(Olddir): #如果是文件夹则跳过
    #     continue
    path2 = file.replace('_','-')   #将空格替换成下划线
    Newdir = os.path.join(path_,path2) #得到路径+后面需要跟的命名
    os.rename(Olddir,Newdir)#重命名

