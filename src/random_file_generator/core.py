import random
from pathlib import Path

from .mock_data import list_of_categories


def create_directory_path(path_name: str, dry_run: bool = False) -> Path:

    if not isinstance(path_name, str):
        raise TypeError(f"Expected a string, but received {type(path_name).__name__}")

    if not path_name.strip():
        raise ValueError("Folder name cannot be empty")

    absolute_path = Path(path_name)

    if absolute_path.is_absolute():
        raise ValueError("Absolute path is not allowed")

    current_dir = Path.cwd()
    target_dir = current_dir / path_name

    if dry_run:
        return target_dir

    target_dir.mkdir(exist_ok=True, parents=True)

    return target_dir


def generate_random_file_name(list_of_categories: list) -> str:
    random_category = random.choice(list_of_categories)
    random_list_of_ext = list(random_category.keys())
    random_file_ext = random.choice(random_list_of_ext)
    random_file_name = random.choice(random_category[random_file_ext])

    return random_file_name


def create_random_file(
    path_name: str, number_of_file: int, dry_run: bool = False
) -> None:

    if number_of_file < 0:
        raise ValueError("Number of files cannot be negative")
    
    simulated_files = []

    target_directory = create_directory_path(path_name, dry_run=dry_run)

    for file_to_create in range(number_of_file):
        duplicate_count = 1
        file_to_create = generate_random_file_name(list_of_categories)

        created_file = target_directory / file_to_create
        created_file_name = created_file.stem
        created_file_ext = created_file.suffix

        while created_file.exists() or created_file in simulated_files:
            new_file_name = f"{created_file_name}_{duplicate_count}{created_file_ext}"
            created_file = created_file.with_name(new_file_name)

            duplicate_count += 1

        simulated_files.append(created_file)

        if dry_run:
            print(f"Simulated file: {created_file.parent.name}/{created_file.name}")

        else:
            created_file.touch()
            print(f"Created: {created_file.parent.name}/{created_file.name}")
