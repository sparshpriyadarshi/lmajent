import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the python program with optional args and returns the output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "path to the python script file, has .py extension",
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments to be passed to the python file invocation",
                    "items": {"type": "string"},
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    try:
        abs_work_dir = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(abs_work_dir, file_path))
        target_file_allowed = (
            os.path.commonpath([abs_work_dir, target_file_path]) == abs_work_dir
        )

        if target_file_allowed == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        absolute_file_path = os.path.abspath(target_file_path)  # this is a py file
        command = ["python", absolute_file_path]
        if args != None:
            command.extend(args)

        completed_python_process = subprocess.run(
            args=command, cwd=abs_work_dir, text=True, capture_output=True, timeout=30
        )
        result = "\n"
        retcode = completed_python_process.returncode
        stdo, stde = completed_python_process.stdout, completed_python_process.stderr
        if retcode != 0:
            result += f"Process exited with code {retcode}\n"
        if len(stdo) == 0 and len(stde) == 0:
            result += "No output produced\n"
        else:
            result += f"STDOUT:{stdo}\n"
            result += f"STDERR:{stde}\n"

        return result

    except Exception as e:
        return f"Error: executing Python file: {e}"
