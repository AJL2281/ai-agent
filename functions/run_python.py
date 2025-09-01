import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="A way for the LLM to run any Python file necessary to accomplish the action needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="This is the file that will be executed.",
            ),

            "args": types.Schema(
                type=types.Type.OBJECT,
                description="An object of flags that will change the outcome of the executed file.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(["python", abs_file_path] + args, cwd=abs_working_dir,timeout=30, capture_output=True)
        stdout_process = completed_process.stdout
        stderr_process = completed_process.stderr

        if not stdout_process and not stderr_process:
            return "No output produced."

        output = f"STDOUT:{stdout_process.decode()}STDERR:{stderr_process.decode()}"
        if completed_process.returncode != 0:
            output += f"Process exited with code {completed_process.returncode}"
        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"