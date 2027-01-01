import re


def clean_text(text):

    if not text:
        return ""

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove leading and trailing whitespace
    return text.strip()
