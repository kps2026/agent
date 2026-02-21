# functions/run_python_file.py

import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    """
    Executes a Python file within the working directory.
    
    Args:
        working_directory: The base working directory (e.g., "calculator")
        file_path: The path to the Python file to execute (e.g., "main.py")
        args: Optional list of command-line arguments to pass to the script
    
    Returns:
        Output from the script or error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)
        
        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        # Validate that target_file is within working_directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # Check if target exists and is a regular file
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # Check if file is a Python file
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        # Build the command
        command = ["python", target_file]
        
        # Add arguments if provided
        if args:
            command.extend(args)
        
        # Run the subprocess
        result = subprocess.run(
            command,
            cwd=working_dir_abs,  # Set working directory
            capture_output=True,   # Capture stdout and stderr
            text=True,             # Decode output to strings
            timeout=30             # 30 second timeout
        )
        
        # Build output string
        output_parts = []
        
        # Check return code
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
        
        # Check if any output was produced
        has_output = result.stdout or result.stderr
        
        if not has_output:
            output_parts.append("No output produced")
        else:
            # Add stdout if present
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            
            # Add stderr if present
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")
        
        return "\n".join(output_parts)
    
    except subprocess.TimeoutExpired:
        return f"Error: executing Python file: Process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"
    



schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a Python file within the working directory with optional command-line arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Optional list of command-line arguments to pass to the Python script",
                    "items": {
                        "type": "string"
                    },
                },
            },
            "required": ["file_path"],
        },
    },
}