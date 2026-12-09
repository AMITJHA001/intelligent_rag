from pathlib import Path


ALLOW_EXTENSIONS = [
    ".pdf",
    ".docx",
    ".doc",
    ".txt",
    ".md",
    ".csv",
    ".xlsx",
]

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


def validate_file(filename:str,file_size:str):

    extension = Path(filename).suffix.lower()
    if extension not in ALLOW_EXTENSIONS:
        raise ValueError("Unsupported fie format")

    if file_size > MAX_FILE_SIZE:
        raise ValueError("File size exceeds the maximum allowed limit of 10 MB")


    return extension
