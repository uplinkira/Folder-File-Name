def remove_initial_characters(text, num_chars=3):
    # 按行分割文本
    lines = text.split('\n')
    # 从每一行的开头移除指定数量的字符
    trimmed_lines = [line[num_chars:] if len(line) > num_chars else '' for line in lines]
    # 将处理后的行合并回一个字符串
    return '\n'.join(trimmed_lines)

# 示例文本
sample_text = """#P-1919-1938-WW1toWW2
#P-1939-1949-WW2New
#P-1940-1944
#P-1950-1954
#P-1955-1959
#P-1960-1964
#P-1961-1964
#P-1965-1969
#P-1970-1974
#P-1975-1979
#P-1980-1984
#P-1985-1989
#P-1990-1994
#P-1991-1994
#P-1995-1999
#P-2000-2004
#P-2001-2004
#P-2005-2009
#P-2010-2014
#P-2015-2019
#P-2020-2024"""

# 调用函数并打印结果
result = remove_initial_characters(sample_text)
print(result)
