# call_function.py

import json
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

# List of available functions for the LLM (OpenAI/ZhipuAI format)
available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,
]

# Map of function names to actual functions
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}


def call_function(function_call, verbose=False):
    """
    Calls one of the available functions and returns its result.

    Args:
        function_call: object with .name and .arguments (JSON string)
        verbose: If True, print detailed function call information

    Returns:
        The result of the function call as a string
    """
    function_name = function_call.name or ""

    # Parse arguments from JSON string
    args = json.loads(function_call.arguments) if function_call.arguments else {}

    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name not in function_map:
        return json.dumps({"error": f"Unknown function: {function_name}"})

    args["working_directory"] = "./calculator"

    function_result = function_map[function_name](**args)

    return json.dumps({"result": function_result})