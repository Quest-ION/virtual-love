import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        # 1 & 2: Resolve paths
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # 3: Verify target is inside working directory
        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # 4: Verify the file path exists
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # 5. Verify if file name ends with ".py"
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # if args exist, extend the command line
        command = ["python", target_path]
        if args:
            command.extend(args)

        # 7. Secure running, run script safely
        result = subprocess.run(
            command, cwd=working_dir_abs, # set the working dir.
            capture_output=True, # capture stdout and stderr
            text=True, #Decode output to strings
            timeout=30 # Timeout after 30 seconds
        )
        
        output = ""
        if result.returncode != 0:
            output += f"Process exited with code X{result.returncode}"

        # Check if there's any output at all
        if not result.stdout and not result.stderr:
            output += "No output produced"

        else:
            if result.stdout:
                output += f"STDOUT: {result.stdout}"
            if result.stderr:
                output += f"STDERR: {result.stderr}"
        
        return output

    except Exception as e:
        # The assignment specifically asks for this prefix:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file with optional command-line arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of arguments to pass to the script.",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)