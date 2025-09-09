import os
import sys
from pathlib import Path
from random import choices
from string import ascii_lowercase as alphabet

if __name__ == "__main__":
    print('Enter the digit "1" when prompted for a password')

    random_name = "".join(choices(alphabet, k=8))
    temp_dir = Path(f"test_{random_name}")
    temp_dir.mkdir()

    temp_file = Path(temp_dir) / "test.txt"
    temp_file.write_text("Hello, World!")

    def delete_temp_files():
        temp_file.unlink()
        temp_dir.rmdir()

    res = os.system(f"python3 dirage.py {temp_dir}")

    if res != 0:
        sys.exit("Error: dirage.py failed")

    age_file = temp_dir.with_suffix(".age")

    if not age_file.exists():
        sys.exit("TEST FAILED: .age file was not created")

    delete_temp_files()

    os.system(f"python3 dirage.py {age_file}")

    if res != 0:
        sys.exit("Error: dirage.py failed")

    if not temp_dir.exists():
        sys.exit("TEST FAILED: temp_dir was not created")

    if not temp_file.exists():
        sys.exit("TEST FAILED: temp_file was not created")

    if temp_file.read_text() != "Hello, World!":
        sys.exit("TEST FAILED: temp_file contents are incorrect")

    delete_temp_files()
    age_file.unlink()

    print("TEST PASSED")
