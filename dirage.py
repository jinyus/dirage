#! /usr/bin/env python3

# wrapper around age cli tool to conveniently encrypt and decrypt
# folders by adding the files to a tarball then running the age tool on it


import os
import sys
from pathlib import Path


def encrypt(folder: Path):
    tar_file = f"{folder}.tar"

    print(f"Creating tarball for {folder}...")
    res = os.system(f"tar -cf {tar_file} -C {folder} .")

    if res != 0:
        sys.exit(f"Failed to create tarball for {folder}.")

    print(f"Encrypting {tar_file}...")
    res = os.system(f"age -p {tar_file} > {folder}.age")

    if res != 0:
        sys.exit(f"Failed to encrypt {folder}.")

    Path(tar_file).unlink()

    print(f"Successfully encrypted {folder}.")


def decrypt(age_file: Path):
    tar_file = age_file.with_suffix(".tar")

    print(f"Decrypting {age_file}...")
    res = os.system(f"age -d {age_file} > {tar_file}")

    if res != 0:
        sys.exit(f"Failed to decrypt {age_file}.")

    print(f"Unpacking {tar_file}...")
    res = os.system(f"tar -xf {tar_file} --one-top-level")

    if res != 0:
        sys.exit(f"Failed to unpack {tar_file}.")

    Path(tar_file).unlink()

    print(f"Successfully decrypted {age_file}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: dirage.py <age file/folder>")

    target = sys.argv[1].strip()

    if not Path(target).exists():
        sys.exit(f'Target file/folder "{target}" does not exist.')

    target_path = Path(target)

    if target_path.is_dir():
        encrypt(target_path)
    elif target_path.is_file() and target_path.suffix == ".age":
        decrypt(target_path)
    else:
        sys.exit(f'Unknown target type for "{target}".')
