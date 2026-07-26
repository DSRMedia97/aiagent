import os
from google.genai import types

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        is_dir = os.path.isdir(target_dir)
        if not is_dir:
            return f'Error: "{directory}" is not a directory'
        else:
            res = os.listdir(target_dir)
            ret_list: list[str] = []
            for file in res:
                file_path = target_dir + "/" + file
                file_is_dir = os.path.isdir(file_path)
                file_size = os.path.getsize(file_path)
                ret_list.append(f"- {file}: file_size={file_size} bytes, is_dir={file_is_dir}")
            return "\n".join(ret_list)
    except Exception as e:
        return f'Error: {e}'
    


