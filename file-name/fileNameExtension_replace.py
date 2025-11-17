import os
import shutil

def rename_files(directory, old_extension, new_extension, recursive=False):
    """
    Rename files in a directory, with an option to include subdirectories.
    
    Args:
        directory (str): Path to the directory.
        old_extension (str): Original file extension to look for.
        new_extension (str): New file extension to apply.
        recursive (bool): If True, process subdirectories; otherwise, only the given directory.
    """
    # Use os.walk if recursive, else listdir for the current directory
    if recursive:
        for root, _, files in os.walk(directory):
            for filename in files:
                if filename.endswith(old_extension):
                    old_file = os.path.join(root, filename)
                    new_file = os.path.join(root, filename[:-len(old_extension)] + new_extension)
                    shutil.move(old_file, new_file)
                    print(f"Renamed '{old_file}' to '{new_file}'")
    else:
        for filename in os.listdir(directory):
            if filename.endswith(old_extension):
                old_file = os.path.join(directory, filename)
                new_file = os.path.join(directory, filename[:-len(old_extension)] + new_extension)
                shutil.move(old_file, new_file)
                print(f"Renamed '{old_file}' to '{new_file}'")

    print("All relevant files have been renamed.")

# Specify the directory path
directory = r"D:\Desktop\mihuashi_Rule"
# Specify the original and new file extensions
old_extension = '.md'
new_extension = '.docx'
# Specify whether to process subdirectories
recursive = True  # Change to False if you don't want to include subdirectories

# Call the function
rename_files(directory, old_extension, new_extension, recursive)
