import random
from pathlib import Path
from mock_data import list_of_categories


def create_directory_path(path_name: str) -> Path:

    if not isinstance(path_name, str):
        raise TypeError(f"Expected a string, but received {type(path_name).__name__}")

    if not path_name.strip():
        raise ValueError("Folder name cannot be empty")

    absolute_path = Path(path_name)

    if absolute_path.is_absolute():
        raise ValueError("Absolute path is not allowed")

    current_dir = Path.cwd()
    target_dir = current_dir / path_name
    target_dir.mkdir(exist_ok=True, parents=True)

    return target_dir


def generate_random_file_name(list_of_categories: list) -> str:
    random_category = random.choice(list_of_categories)
    random_list_of_ext = list(random_category.keys())
    random_file_ext = random.choice(random_list_of_ext)
    random_file_name = random.choice(random_category[random_file_ext])

    return random_file_name


def create_random_file(number_of_file_to_create: int):

    pass
