import os
# import json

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
    # remember...no exceptions, because lms only know text....
    try:
        # important sanitization...
        abs_work_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_work_dir, directory))
        target_dir_allowed = (
            os.path.commonpath([abs_work_dir, target_dir]) == abs_work_dir
        )

        if target_dir_allowed == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        # everything looks good....

        infos = []
        target_dir_items = os.listdir(target_dir)
        for dir_item in target_dir_items:
            this_path = os.path.join(target_dir, dir_item)
            file_size = os.path.getsize(this_path)
            is_dir = os.path.isdir(this_path)
            info = f"- {dir_item}: file_size={file_size} bytes, is_dir={is_dir}"
            infos.append(info)

        # return f'Success: "{directory}" is within the working directory'
        listings = "\n".join(infos)
        return listings

    except Exception as e:
        return f"Error: Runtime exception occured while getting file info\n{e}"
