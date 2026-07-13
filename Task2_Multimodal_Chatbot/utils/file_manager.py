import os


def file_exists(file_path):
    """
    Check whether a file exists.
    """
    return os.path.exists(file_path)


def create_folder(folder_name):
    """
    Create a folder if it doesn't already exist.
    """
    os.makedirs(folder_name, exist_ok=True)