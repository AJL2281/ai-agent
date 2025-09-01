import os
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    absolute_working_dir = os.path.abspath(working_directory)
    absolute_path = os.path.abspath(os.path.join(working_directory, directory))

    if not absolute_path.startswith(absolute_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


    if not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'

    try:
        list_dir = os.listdir(absolute_path)
        list_str = []

        for i in list_dir:
            full_path_item = os.path.join(absolute_path, i)
            file_size = os.path.getsize(full_path_item)

            if os.path.isdir(full_path_item):
                is_dir = True
            else:
                is_dir = False

            i_str = f'- {i}: file_size={file_size} bytes, is_dir={is_dir}'
            list_str.append(i_str)


        return "\n".join(list_str)

    except Exception as e:
        return f"Error: {str(e)}"