import os
path_ = 'C:\Users'
#path_ = 'C:\Users'
#输入路径名后面不要加\
filelist = os.listdir(path_) #该文件夹下所有的文件（包括文件夹）

for file in filelist:
    print(file)
for file in filelist: #遍历所有文件
    Olddir=os.path.join(path_,file) #原来的文件路径
    # if os.path.isdir(Olddir): #如果是文件夹则跳过
    #     continue
    path2 = file.replace(' ','-')   #将前者替换成后者
    Newdir = os.path.join(path_,path2) #得到路径+后面需要跟的命名
    os.rename(Olddir,Newdir)#重命名