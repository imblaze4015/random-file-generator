from pathlib import Path

import pytest

from src.random_file_generator import core


@pytest.fixture
def mock_current_dir(monkeypatch, tmp_path):
    monkeypatch.setattr(Path, "cwd", lambda: tmp_path)
    return tmp_path


class TestCreateDirectoryPath:
    def test_create_directory_path_success(self, mock_current_dir):

        test_folder_name = "my_test_folder"

        returned_path = core.create_directory_path(test_folder_name)

        expected_path = mock_current_dir / test_folder_name

        assert returned_path == expected_path
        assert returned_path.is_dir()

    def test_create_directory_path_already_exists(self, mock_current_dir):

        test_folder_name = "my_test_folder"

        pre_exist_path = mock_current_dir / test_folder_name
        pre_exist_path.mkdir()

        returned_path = core.create_directory_path(test_folder_name)

        assert pre_exist_path == returned_path
        assert returned_path.is_dir()

    def test_create_directory_path_empty_raises_error(self, mock_current_dir):

        invalid_folder_name = ""

        with pytest.raises(ValueError) as exc_info:
            core.create_directory_path(invalid_folder_name)

        assert str(exc_info.value) == "Folder name cannot be empty"

    def test_create_directory_path_absolute_raises_error(self, mock_current_dir):

        invalid_absolute_folder_name = "/abosulute/path/to/somwhere"

        with pytest.raises(ValueError) as exc_info:
            core.create_directory_path(invalid_absolute_folder_name)

        assert str(exc_info.value) == "Absolute path is not allowed"

    @pytest.mark.parametrize(
        "bad_input", [123, 12.3, ["folder"], {"name": "dictionary"}, True, None]
    )
    def test_create_directory_invalid_types_raises_error(self, mock_current_dir, bad_input):

        with pytest.raises(TypeError) as exc_info:
            core.create_directory_path(bad_input)

        expected_type = type(bad_input).__name__

        assert str(exc_info.value) == f"Expected a string, but received {expected_type}"
