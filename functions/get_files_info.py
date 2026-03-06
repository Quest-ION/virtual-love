import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        # 1 & 2: Resolve paths
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # 3: Verify target is inside working directory
        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        # 4: Verify it is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        #Step 2: Gathering Metadata
        #Once we know the path is safe, we iterate through the files and folders to gather stats.
        #1. List Items: Use os.listdir(target_dir) to get a list of every name in that folder.
        #2. Loop and Format: For each item, you need to find the full path to that specific file to check its size and type.
        #3. String Building: Append each result to a list or a string in the required format: - name: file_size=X bytes, is_dir=Y.

        items = os.listdir(target_dir)
        lines = []

        for item in items:
            item_path  = os.path.join(target_dir, item)
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            lines.append(f"-{item}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(lines)
    
    except Exception as e:
        return f"Error: {str(e)}"
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)