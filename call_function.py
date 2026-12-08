from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file
import json
from collections.abc import Callable
from config import AGENT_WORKSPACE

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_write_file,
    schema_run_python_file,
]

def call_function(tool_call, working_directory: str = AGENT_WORKSPACE, verbose: bool = False) -> dict:
    function_name: str = tool_call.function.name
    function_args: dict = json.loads(tool_call.function.arguments or "{}")
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    function_map: dict[str, Callable[..., str]] = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "write_file": write_file,
        "run_python_file": run_python_file,
    }

    if function_name not in function_map.keys():
        return {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": f"Error: Unknown function: {function_name}",
        }

    # IMP: Injecting custom cwd...
    function_args["working_directory"] = working_directory
    # INVOKE!
    result = function_map[function_name](**function_args)
    resp = {"role": "tool", "tool_call_id": tool_call.id, "content": result}

    return resp
