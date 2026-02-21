# functions/get_file_content.py

import os
from config import MAX_FILE_CHARS

def get_file_content(working_directory, file_path):
    """
    Reads and returns the content of a file within the working directory.
    
    Args:
        working_directory: The base working directory (e.g., "calculator")
        file_path: The path to the file to read (e.g., "main.py", "pkg/calculator.py")
    
    Returns:
        File content as a string or an error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Validate that target_file is within working_directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # Check if target is actually a file
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Read the file content
        with open(target_file, 'r', encoding='utf-8') as f:
            content = f.read(MAX_FILE_CHARS)
            
            # Check if file was truncated
            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'
        
        return content
    
    except Exception as e:
        return f"Error: {str(e)}"
    



from google.genai import types

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the content of a file within the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}