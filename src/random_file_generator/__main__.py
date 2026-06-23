import argparse
import sys

from . import core


def main():
    parser = argparse.ArgumentParser(
        description="A tool that generate random files in target folder"
    )

    parser.add_argument(
        "path_name",
        help="""The path to the target folder. 
                    It will create automatically if the folder doesn't exist yet""",
    )

    parser.add_argument(
        "number_of_file",
        type=int,
        default=10,
        nargs="?",
        help="""
                        Number of file to create. Default to 10""",
    )

    parser.add_argument(
        "-d",
        "--dry-run",
        action="store_true",
        help="""This will print a random
                        files but it won't actually create the files""",
    )

    args = parser.parse_args()

    try:
        core.create_random_file(args.path_name, args.number_of_file, args.dry_run)
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
