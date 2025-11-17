# Folder + File Name Tools

A collection of Python utilities for batch processing file names, folder names, and text content. These tools help automate common file management tasks.

## Features

- **File Name Processing**: Batch rename files, replace extensions, modify file names
- **Folder Management**: Get folder lists, create document structures
- **Text Processing**: Modify text content, remove/replace characters, add prefixes
- **Batch Operations**: Process multiple files and folders recursively

## Installation

### Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer

### Setup

```bash
# Install uv (if not already installed)
# Windows PowerShell:
irm https://astral.sh/uv/install.ps1 | iex

# Create and activate virtual environment
uv venv .venv
./.venv/Scripts/Activate.ps1

# Install dependencies (if any)
uv pip install -r requirements.txt
```

**Note**: Most scripts use only Python standard library. Additional dependencies are only needed for specific tools (e.g., `win32com` for Word document processing).

## Project Structure

```
folder-file-name-tool/
├── file-name/              # File name processing tools
├── folder-name/            # Folder name utilities
├── text-modify-python-tool/  # Text content modification tools
└── file2document.py        # Create document folder structure
```

## Usage

### File Name Tools (`file-name/`)

#### Space Replace (`Space_Replace.py`)
Replace spaces in file names with hyphens or other characters.

```bash
# Edit the script to set your path and replacement character
python file-name/Space_Replace.py
```

#### File Extension Replace (`fileNameExtension_replace.py`)
Batch replace file extensions (e.g., `.md` → `.docx`).

```python
# Edit the script to configure:
directory = r"D:\Desktop\mihuashi_Rule"
old_extension = '.md'
new_extension = '.docx'
recursive = True  # Process subdirectories

python file-name/fileNameExtension_replace.py
```

#### Modify File Name (`modify_file_name_remove.py`)
Remove specific characters or patterns from file names.

### Folder Name Tools (`folder-name/`)

#### Get Folder Names (`folderName_get.py`)
List all folders in a directory.

```python
# Edit the script to set:
directory_path = 'E:\OneDrive - xrhub\yCoreV\BaseBio\K+Basis'
include_subfolders = False  # True to include subdirectories

python folder-name/folderName_get.py
```

### Text Modification Tools (`text-modify-python-tool/`)

#### Text Replace (`textReplace.py`)
Replace text patterns in each line.

```python
# Edit the script to configure:
target_text = "-"
replacement_text = "/"

python text-modify-python-tool/textReplace.py
```

#### Text Add Prefix (`textAdd.py`)
Add a prefix to each line.

```python
# Edit the script to configure:
prefix = '#P/'

python text-modify-python-tool/textAdd.py
```

#### Delete Chinese from Folders (`delete_folder_cn.py`)
Remove Chinese characters from Word documents (`.doc` files).

**Requires**: `pywin32` package
```bash
uv pip install pywin32
```

```python
# Edit the script to set:
folder_path = r"C:\Users\..."

python text-modify-python-tool/delete_folder_cn.py
```

#### Delete CN/EN Lines (`delete_CN_EN_line.py`)
Remove Chinese or English text from content.

```python
# Functions available:
# - remove_chinese(text)  # Remove Chinese characters
# - remove_english(text)   # Remove English words
# - remove_non_ascii(text)  # Remove non-ASCII characters

python text-modify-python-tool/delete_CN_EN_line.py
```

### Document Structure Creator (`file2document.py`)

Create folder structures for files (e.g., create a folder for each `.md` file).

```bash
# Basic usage
python file2document.py "D:/Desktop/5+draft"

# Specify file types
python file2document.py "D:/Desktop/5+draft" --file-types md txt pdf

# Limit search depth
python file2document.py "D:/Desktop/5+draft" --file-types md --max-depth 2
```

**Options:**
- `source_path`: Source directory path
- `--file-types`: File extensions to process (e.g., `md txt pdf`)
- `--max-depth`: Maximum subdirectory depth (0 = current directory only)

## Tool Categories

### 1. File Name Processing
- `Space_Replace.py` - Replace spaces in file names
- `fileNameExtension_replace.py` - Batch replace file extensions
- `modify_file_name_remove.py` - Remove characters from file names
- `print_playlist.py` / `print_playlist_full.py` - Print playlist information

### 2. Folder Management
- `folderName_get.py` - List folder names in a directory

### 3. Text Content Processing
- `textReplace.py` - Replace text patterns line by line
- `textAdd.py` - Add prefix to each line
- `textReduceStart.py` - Remove content from line start
- `delete_CN_EN_line.py` - Remove Chinese/English text
- `delete_folder_cn.py` - Remove Chinese from Word documents

### 4. Document Structure
- `file2document.py` - Create folder structure for files

## Important Notes

⚠️ **Backup First**: Always backup your files before running batch operations.

⚠️ **Edit Scripts**: Most scripts require editing the hardcoded paths and parameters before use.

⚠️ **Test on Small Dataset**: Test scripts on a small subset of files before processing large directories.

## Dependencies

Most tools use only Python standard library. Additional dependencies:

- `pywin32` - Required for `delete_folder_cn.py` (Word document processing)
  ```bash
  uv pip install pywin32
  ```

## Examples

### Example 1: Replace File Extensions
```bash
# Edit fileNameExtension_replace.py
directory = r"D:\MyFiles"
old_extension = '.txt'
new_extension = '.md'
recursive = True

python file-name/fileNameExtension_replace.py
```

### Example 2: Create Document Folders
```bash
# Create folders for all .md files in a directory
python file2document.py "D:/Documents" --file-types md --max-depth 3
```

### Example 3: List Folders
```bash
# Edit folderName_get.py
directory_path = 'D:/Projects'
include_subfolders = True

python folder-name/folderName_get.py
```

## Contributing

Feel free to improve these tools or add new utilities for file and folder management.

## License

This project is provided as-is for personal use and automation tasks.

# Folder-File-Name
