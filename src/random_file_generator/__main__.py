import sys

from . import core


def main():

    default_number = 10

    if len(sys.argv) < 2:
        raise ValueError("Enter the folder name and number of file to create")
        sys.exit(1)

    elif len(sys.argv) == 2:
        core.create_random_file(path_name=sys.argv[1], number_of_file=default_number)

    elif len(sys.argv) == 3:
        core.create_random_file(path_name=sys.argv[1], number_of_file=int(sys.argv[2]))

    elif len(sys.argv) == 4:
        if sys.argv[3] == "--dry-run":
            core.create_random_file(
                path_name=sys.argv[1], number_of_file=int(sys.argv[2]), dry_run=True
            )
        else:
            raise ValueError(f"error: {sys.argv[3]} is invalid command")
            sys.exit(1)


if __name__ == "__main__":
    main()
