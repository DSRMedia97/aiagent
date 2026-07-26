import os
import subprocess
from google.genai import types

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file within the working directory and returns its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, file_path))
        valid_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        is_file = os.path.isfile(target_dir)
        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        end_str = file_path[-3:]
        if end_str != '.py':
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if args is not None:
            command.extend(args)
        
        process_result = subprocess.run(args=command, 
                                        capture_output=True,
                                        text=True,
                                        timeout=30.0)
        output: str = ""
        if process_result.returncode != 0:
            output += f"Process exited with code {process_result.returncode}"
        if len(process_result.stderr) <= 0 and len(process_result.stdout) <= 0:
            output += f"No output produced"
        else:
            output += f"STDOUT: {process_result.stdout}"
            output += f"STDERR: {process_result.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    