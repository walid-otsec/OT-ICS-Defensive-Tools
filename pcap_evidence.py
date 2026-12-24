import argparse
import hashlib
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as capture:
        for chunk in iter(lambda: capture.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="Generate a SHA-256 fingerprint for a capture file."
    )
    parser.add_argument("file", type=Path)
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error("Capture file not found.")

    print(f"File: {args.file.name}")
    print(f"Size: {args.file.stat().st_size:,} bytes")
    print(f"SHA-256: {sha256_file(args.file)}")


if __name__ == "__main__":
    main()
