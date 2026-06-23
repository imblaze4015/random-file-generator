import sys

import pytest

from src.random_file_generator.__main__ import main


@pytest.fixture
def list_of_not_positive_int():
    values = [-1, 1.2, "string"]
    return values


@pytest.fixture
def path_to_core():
    return "src.random_file_generator.__main__.core.create_random_file"


def test_main_passes_arguments_to_core(mocker, path_to_core):

    mocker.patch.object(
        sys, "argv", ["generate-random-file", "my_folder", "5", "--dry-run"]
    )

    mocker_core = mocker.patch(path_to_core)

    main()

    mocker_core.assert_called_once_with("my_folder", 5, True)


def test_main_raises_error_if_no_arguments(mocker):

    mocker.patch.object(sys, "argv", ["random-file-generator"])

    with pytest.raises(SystemExit):
        main()


def test_main_number_of_file_default_10(mocker, path_to_core):

    mocker.patch.object(sys, "argv", ["generate-random-file", "my_folder"])

    mocker_core = mocker.patch(path_to_core)

    main()

    mocker_core.assert_called_once_with("my_folder", 10, False)


def test_main_raises_error_if_file_count_not_integer(mocker, list_of_not_positive_int):

    mocker.patch.object(
        sys, "argv", ["generate-random-file", "my_folder", list_of_not_positive_int]
    )

    with pytest.raises(TypeError):
        main()
