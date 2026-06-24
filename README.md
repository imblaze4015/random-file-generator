# Random File Generator

A Python tool that generates randomly named files inside a chosen directory.

## Features

- Creates any number of randomly named files (default: 10)
- Automatically creates the target folder if it doesn't exist
- Handles duplicate names by appending a counter (`file.txt`, `file_1.txt`, …)
- Safe dry-run mode (see what would be created without writing to disk)
- Prevents absolute paths – works only relative to the current directory
- Zero external dependencies – pure Python standard library

## Installation

1. **Clone the repository:**  
   ```bash
    git clone https://github.com/imblaze4015/random-file-generator.git
   ```

2. **Create and activate a virtual environment:**
    ```bash
    # Linux/macOS
    python3 -m venv .venv
    source .venv/bin/activate

    # Windows
    python -m venv .venv
    .venv\Scripts\activate
    ```

3. **Install the project and test dependencies:**
    ```bash
    pip install -e ".[test]"
    ```

4. **Run the tests to confirm everything works:**
    ```bash
    pytest
    ```

## Usage

**Command line**

After installation, the command generate-random-file is available globally.

```bash
# Create 10 random files in a folder called "my_data"
generate-random-file my_data

# Create 5 files
generate-random-file my_data 5

# Dry run – preview the files without creating them
generate-random-file my_data --dry-run
```

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.