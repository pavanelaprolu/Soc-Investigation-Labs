import csv
import hashlib
from pathlib import Path
from datetime import datetime, timezone

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Evidence register
REGISTER_FILE = (
    BASE_DIR / "data" / "day-09" / "evidence-register.csv"
)

# Output report
OUTPUT_FILE = (
    BASE_DIR / "reports" / "day-10" / "evidence-sha256.csv"
)


def calculate_sha256(file_path):

    sha256_hash = hashlib.sha256()

    with file_path.open("rb") as file:

        for chunk in iter(
            lambda: file.read(4096), b""
        ):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def main():

    if not REGISTER_FILE.exists():

        print("Evidence register not found.")
        return

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    evidence_files = {}

    with REGISTER_FILE.open(
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            relative_path = row["Source"].strip()

            evidence_files[relative_path] = True

    results = []

    for relative_path in sorted(evidence_files):

        file_path = BASE_DIR / relative_path

        if not file_path.is_file():

            print(f"WARNING: Evidence not found: {relative_path}")

            results.append({
                "File": relative_path,
                "SHA256": "NOT FOUND",
                "Size_Bytes": "",
                "Status": "Missing"
            })

            continue

        file_hash = calculate_sha256(file_path)

        file_size = file_path.stat().st_size

        results.append({

            "File": relative_path,
            "SHA256": file_hash,
            "Size_Bytes": file_size,
            "Status": "Hash Generated"

        })

        print(f"\nEvidence: {relative_path}")
        print(f"SHA256: {file_hash}")
        print(f"Size: {file_size} bytes")

    with OUTPUT_FILE.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "File",
            "SHA256",
            "Size_Bytes",
            "Status"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print("\n================================")
    print("EVIDENCE INTEGRITY ANALYSIS")
    print("================================")

    print(f"Total evidence files: {len(results)}")

    generated = sum(
        1 for item in results
        if item["Status"] == "Hash Generated"
    )

    missing = len(results) - generated

    print(f"Hashes generated: {generated}")
    print(f"Missing files: {missing}")

    print("\nReport saved successfully:")
    print(OUTPUT_FILE)


if __name__ == "__main__":

    main()