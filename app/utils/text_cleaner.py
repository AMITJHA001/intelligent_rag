import re


def clean_text(text: str) -> str:

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove null characters
    text = text.replace("\x00", "")

    # Remove standalone decorative bullets
    text = re.sub(r"(?m)^\s*[•·▪◦]+\s*$", "", text)

    # Remove standalone empty numbered list markers
    text = re.sub(r"(?m)^\s*\d+[.)]\s*$", "", text)

    # Normalize multiple spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces before newlines
    text = re.sub(r" *\n", "\n", text)

    # Join single line breaks
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

    # Normalize excessive newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove leading/trailing whitespace
    text = text.strip()

    return text