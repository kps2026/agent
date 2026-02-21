# functions/write_file.py

import os

def write_file(working_directory, file_path, content):
    """
    Writes content to a file within the working directory.
    
    Args:
        working_directory: The base working directory (e.g., "calculator")
        file_path: The path to the file to write (e.g., "test.txt", "pkg/new.txt")
        content: The content to write to the file
    
    Returns:
        Success message or error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Validate that target_file is within working_directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        # Check if target is an existing directory
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        # Create parent directories if they don't exist
        parent_dir = os.path.dirname(target_file)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        
        # Write content to file
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error: {str(e)}"
    

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes or overwrites content to a file within the working directory, creating parent directories if needed",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}