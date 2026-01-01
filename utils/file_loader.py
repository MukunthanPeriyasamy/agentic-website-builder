
def load_file_content(file_path: str) -> str:
    """
    Reads the content from a text file.

    Args:
        file_path (str): The path to the file to read.

    Returns:
        str: The content of the file. Returns an empty string if the file is empty.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return ""
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return ""
