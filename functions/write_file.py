import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a file. Takes in the filepath to the target and content string; creates directories if needed.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "target file path, relative to working directory (default is current working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "text content to write to the file described by file_path.",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))
        target_file_allowed = (
            os.path.commonpath([abs_work_dir, target_file_path]) == abs_work_dir
        )

        if target_file_allowed == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        target_file_dir = os.path.dirname(target_file_path)
        if target_file_dir == target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(target_file_dir, exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: Runtime exception occured while writing to file. {e}"
