import os
import shutil
from fastapi import UploadFile

from app.parsers.layers_parser import parse_layers_xml

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def process_xml_file(file: UploadFile):
    """
    Saves uploaded XML temporarily, parses it,
    and deletes file after parsing.
    """

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        parsed_data = parse_layers_xml(file_path)
    finally:
        # Always cleanup
        if os.path.exists(file_path):
            os.remove(file_path)

    return parsed_data
