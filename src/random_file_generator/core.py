import random
from pathlib import Path
from mock_data import dict_list

def create_directory_path(path_name: str) -> Path:
    current_dir = Path.cwd()
    target_dir = current_dir / path_name
    target_dir.mkdir(exist_ok=True, parents=True)
    
    return target_dir

def generate_random_file_name(dict_list: list) -> str:
    random_dict = random.choice(dict_list)
    random_ext_list = list(random_dict.keys())
    random_file_ext = random.choice(random_ext_list)
    random_file_name = random.choice(random_dict[random_file_ext])
    
    return random_file_name

def create_random_file(number_of_file_to_create: int):
    
    pass

