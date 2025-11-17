import re

def remove_paragraphs(text):
    # 定义正则表达式模式匹配多个段落
    pattern = r'([\u4e00-\u9fa5]+[\r\n]+)+'

    # 使用sub()函数替换匹配的多个段落为单个换行符
    result = re.sub(pattern, '\n', text)

    return result
# 以上代码使用Python中的re模块来实现正则表达式匹配，将包含多个段落的文本替换为单个换行符。您可以将此代码运用到您所需的项目中，以删除包含多个段落的文本。

def remove_non_ascii(text):
    # 去掉非ASCII字符（即中文、英文以外的字符）
    return re.sub(r'[^\x00-\x7F]+',' ', text)

def remove_english(text):
    # 去掉英文单词
    return re.sub(r'\b\w+\b', ' ', text)

def remove_chinese(text):
    # 去掉中文汉字
    return re.sub(u'[\u4e00-\u9fa5]+','',text)

# 示例用法
text = remove_paragraphs(text)
text = "这是第一段。 (This is the first paragraph.)"
#text = remove_non_ascii(text)
#text = remove_english(text)
text = remove_chinese(text)
print(text)