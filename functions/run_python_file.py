import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file with optional command line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file to execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional command line arguments",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs=os.path.abspath(working_directory)
        absolute_file_path  = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_path=(
           os.path.commonpath([working_dir_abs, absolute_file_path ]) == working_dir_abs
        )
        if not valid_target_path:
           return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(absolute_file_path ):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", absolute_file_path]
        if args:
            command.extend(args)
        running_process=subprocess.run(command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30,)
        output = ""
        if running_process.returncode != 0:
            output=f"Process exited with code {running_process.returncode }"

        if not running_process.stdout and not running_process.stderr:
            output += "No output produced"

        if running_process.stdout:
            output += f"STDOUT:\n{running_process.stdout}"

        if running_process.stderr:
            output += f"STDERR:\n{running_process.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"






