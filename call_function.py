from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}

available_functions = [
    types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )
]

def call_function(function_call, verbose=False):
    # Step 4: Get the name safely
    function_name = function_call.name or ""
    
    # Step 2: Logging
    if verbose:
        print(f"Calling function: {function_name} ({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    # Step 5: Error handling for unknown functions
    if function_name not in function_map:
        return types.Part.from_function_response(
            name=function_name,
            response={"error": f"Unknown function: {function_name}"},
        )

    # Step 6 & 7: Handle arguments and set working directory
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    # Step 8: Call the actual function using ** unpacking
    function_to_call = function_map[function_name]
    function_result = function_to_call(**args)

    # Step 9: Wrap the result in a types.Content object
    return types.Part.from_function_response(
        name=function_name,
        response={"result": function_result},
    )