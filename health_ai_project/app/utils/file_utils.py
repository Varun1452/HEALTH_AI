from fastapi import UploadFile


def validate_xml_file(file: UploadFile):
    """
    Validates uploaded file is an XML
    """

    if not file.filename:
        return False, "No file uploaded"

    if not file.filename.lower().endswith(".xml"):
        return False, "Only XML files are supported"

    return True, None
