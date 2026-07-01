from pypdf import PdfReader


def extract_text_from_pdf(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    # Clean unwanted words
    text = text.replace("Question:", "")
    text = text.replace("Answer:", "")
    text = text.replace("Output:", "")
    text = text.replace("\t", " ")
    text = text.replace("\r", " ")

    # Remove extra blank lines
    while "\n\n" in text:
        text = text.replace("\n\n", "\n")

    return text.strip()