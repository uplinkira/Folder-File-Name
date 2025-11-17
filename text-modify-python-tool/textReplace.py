def replace_text_in_lines(text, target, replacement):
    # 按行分割文本
    lines = text.split('\n')
    # 在每一行中查找目标文本并替换
    replaced_lines = [line.replace(target, replacement) for line in lines]
    # 将处理后的行合并回一个字符串
    return '\n'.join(replaced_lines)

# 示例文本和替换规则
sample_text = """#C-Australia
#C-Palestine
#C-Africa
#C-NorthAfrica
#C-SouthAfrica
#C-Belgium
#C-Poland
#C-Denmark
#C-Germany
#C-Russia
#C-France
#C-Czech
#C-US
#C-Mexico
#C-SouthKorea
#C-Japan
#C-Jamaica
#C-Switzerland
#C-Soviet
#C-Turkey
#C-Austria-Vienna
#C-Spain
#C-Greece
#C-Hungary
#C-Syria
#C-Iraq
#C-Israel
#C-Italy
#C-India
#C-UK
#C-Vietnam
#C-Mongolia"""
target_text = "-"
replacement_text = "/"

# 调用函数并打印结果
result = replace_text_in_lines(sample_text, target_text, replacement_text)
print(result)
