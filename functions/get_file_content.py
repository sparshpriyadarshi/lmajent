import os
from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the text content of the file provided; truncated upto 10000 characters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Relative path to the which needs to be read, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))
        target_file_allowed = (
            os.path.commonpath([abs_work_dir, target_file_path]) == abs_work_dir
        )

        if target_file_allowed == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        content = ""
        more_content = ""
        with open(target_file_path, "r") as f:
            content = f.read(MAX_CHARS)
            more_content = f.read(1)

        if len(more_content) > 0:
            content += (
                f'[...File "{target_file_path}" truncated at {MAX_CHARS} characters]'
            )
        return content

    except Exception as e:
        return (
            f"Error: Runtime exception occured while getting file content; details:{e}"
        )
