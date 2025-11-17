def add_prefix_to_each_line(text, prefix):
    # 按行分割文本
    lines = text.split('\n')
    # 在每一行前添加前缀
    prefixed_lines = [prefix + line for line in lines]
    # 将处理后的行合并回一个字符串
    return '\n'.join(prefixed_lines)

# 示例文本和前缀
sample_text = """1919-1938-WW1toWW2
1939-1949-WW2New
1940-1944
1950-1954
1955-1959
1960-1964
1961-1964
1965-1969
1970-1974
1975-1979
1980-1984
1985-1989
1990-1994
1991-1994
1995-1999
2000-2004
2001-2004
2005-2009
2010-2014
2015-2019
2020-2024"""
prefix = '#P/'

# 调用函数并打印结果
result = add_prefix_to_each_line(sample_text, prefix)
print(result)
