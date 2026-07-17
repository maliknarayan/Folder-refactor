import os
import hashlib
import tkinter as tk
from tkinter import filedialog, messagebox


def file_hash(filepath, chunk_size=8192):
    """Calculate SHA-256 hash of a file."""
    hasher = hashlib.sha256()

    try:
        with open(filepath, "rb") as f:
            while chunk := f.read(chunk_size):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception:
        return None


def find_duplicates(folder):
    hashes = {}
    duplicates = {}

    for root, dirs, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)

            try:
                size = os.path.getsize(path)
            except:
                continue

            # Hash based on size first (faster)
            h = (size, file_hash(path))

            if h[1] is None:
                continue

            if h in hashes:
                duplicates.setdefault(h, [hashes[h]])
                duplicates[h].append(path)
            else:
                hashes[h] = path

    return duplicates


def main():
    root = tk.Tk()
    root.withdraw()

    folder = filedialog.askdirectory(title="Select Folder")

    if not folder:
        return

    duplicates = find_duplicates(folder)

    if not duplicates:
        messagebox.showinfo("Done", "No duplicate files found.")
        return

    output = os.path.join(folder, "DuplicateFiles.txt")

    with open(output, "w", encoding="utf-8") as f:
        for i, files in enumerate(duplicates.values(), 1):
            f.write(f"Duplicate Group {i}\n")
            f.write("-" * 60 + "\n")
            for file in files:
                f.write(file + "\n")
            f.write("\n")

    messagebox.showinfo(
        "Completed",
        f"Found {len(duplicates)} duplicate groups.\n\nSaved report to:\n{output}"
    )


if __name__ == "__main__":
    main()