import re
import pymupdf


def extract_text_from_pdf(file_path):
    """
    Extract text from all pages of a PDF.
    """

    doc = pymupdf.open(file_path)

    text = ""

    for page in doc:
        text += page.get_text("text") + "\n"

    doc.close()

    # Clean excessive spaces
    text = re.sub(r"[ \t]+", " ", text)

    # Clean excessive blank lines
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    return text.strip()


def extract_email(text):
    """
    Extract email address from resume.
    """

    pattern = r"[\w\.-]+@[\w\.-]+\.\w+"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not detected"


def extract_phone(text):
    """
    Extract Indian mobile number.
    """

    pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    if match:
        return match.group()

    return "Not detected"


def extract_name(text):
    """
    Basic name detection.

    Looks at the first few lines of the resume.
    """

    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    ignore_words = [
        "resume",
        "curriculum vitae",
        "software developer",
        "software engineer",
        "aspiring",
        "profile",
        "about me",
        "contact"
    ]

    for line in lines[:15]:

        # Ignore lines containing email/phone
        if "@" in line:
            continue

        if re.search(r"\d{7,}", line):
            continue

        # Ignore common headings
        if line.lower() in ignore_words:
            continue

        # Name usually has 2-4 words
        words = line.split()

        if 2 <= len(words) <= 4:

            if all(
                word.replace(".", "").isalpha()
                for word in words
            ):
                return line

    return "Not detected"