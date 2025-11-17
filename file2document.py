import os
import shutil
from pathlib import Path
import argparse

def create_document_structure(
    source_path: str,
    file_types: list[str] = None,
    max_depth: int = None
) -> None:
    """
    为指定目录下的文件创建对应的文档文件夹结构。
    
    功能说明:
    1. 扫描指定目录及其子目录
    2. 对于每个匹配的文件，创建一个同名文件夹（不含扩展名）
    3. 可以限制扫描的文件类型和目录深度
    
    Args:
        source_path (str): 源文件夹路径，例如 "D:/Desktop/Documents"
        file_types (list[str], optional): 需要处理的文件类型列表，例如 ['.md', '.txt', '.pdf']
            - 如果不指定，则处理所有文件类型
            - 文件类型可以带点号或不带点号，如 '.md' 或 'md'
        max_depth (int, optional): 最大子文件夹搜索深度
            - 0 表示只处理当前目录
            - 1 表示处理当前目录和其直接子目录
            - None 表示处理所有层级的子目录
    
    示例:
        >>> create_document_structure("D:/Desktop/5+draft", ['.md'], 2)
        # 将在 D:/Desktop/5+draft 目录下为所有 .md 文件创建同名文件夹
        # 最多搜索到二级子目录
    """
    def process_directory(current_path: Path, current_depth: int = 0):
        # 检查是否超过最大深度限制
        if max_depth is not None and current_depth > max_depth:
            return
            
        try:
            # 获取当前目录下的所有文件和文件夹
            items = list(current_path.iterdir())
            
            for item in items:
                if item.is_file():
                    # 检查文件类型是否匹配指定的类型列表
                    if file_types is None or item.suffix.lower() in file_types:
                        # 创建与文件同名的文件夹（不含扩展名）
                        doc_folder = item.parent / item.stem
                        if not doc_folder.exists():
                            doc_folder.mkdir(parents=True, exist_ok=True)
                            print(f"✓ 已创建文件夹: {doc_folder}")
                            
                elif item.is_dir():
                    # 递归处理子文件夹，深度加1
                    process_directory(item, current_depth + 1)
                    
        except Exception as e:
            print(f"❌ 处理目录 {current_path} 时出错: {str(e)}")

    # 转换路径为Path对象以便跨平台使用
    source_path = Path(source_path)
    
    # 验证源路径的有效性
    if not source_path.exists():
        raise FileNotFoundError(f"❌ 源路径不存在: {source_path}")
    if not source_path.is_dir():
        raise NotADirectoryError(f"❌ 源路径不是一个目录: {source_path}")
        
    # 标准化文件类型格式，确保都以点号开头
    if file_types:
        file_types = [ft if ft.startswith('.') else f'.{ft}' for ft in file_types]
        print(f"🔍 将处理以下文件类型: {', '.join(file_types)}")
        print(f"📂 最大搜索深度: {max_depth if max_depth is not None else '无限制'}")
    
    # 开始处理文件结构
    print(f"开始处理目录: {source_path}")
    process_directory(source_path)

def main():
    parser = argparse.ArgumentParser(
        description='为指定目录下的文件创建对应的文档文件夹结构。',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s D:/Desktop/5+draft --file-types md --max-depth 2
  %(prog)s "D:/My Documents" --file-types txt pdf --max-depth 1
  %(prog)s D:/Work  # 处理所有文件类型，不限深度
        """
    )
    parser.add_argument('source_path', help='源文件夹路径')
    parser.add_argument('--file-types', nargs='+', help='要处理的文件类型（例如: md txt pdf）')
    parser.add_argument('--max-depth', type=int, help='最大子文件夹搜索深度')
    
    args = parser.parse_args()
    
    try:
        create_document_structure(
            args.source_path,
            args.file_types,
            args.max_depth
        )
        print("✨ 处理完成!")
    except Exception as e:
        print(f"❌ 错误: {str(e)}")

if __name__ == '__main__':
    main()
