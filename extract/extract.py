import os
import zipfile
import glob
from docx import Document
from docling.document_converter import DocumentConverter
import hashlib

converter = DocumentConverter()


def sha1_file(path):
    return hashlib.sha1(open(path, "rb").read()).hexdigest()


def extract_from_txt(path:str) -> str:

    with open(path) as f:
        return f.read()


def extract_from_docx(path:str) -> str:

    text = ""
    temp = Document(path)

    for para in temp.paragraphs:
        text += (para.text + "\n")
    
    return text


def extract_from_other_types(path:str) -> str:

    result = converter.convert(path)
    return result.document.export_to_markdown()


def extract_data(path:str) -> str:

    if path.lower().endswith("txt"):
        return extract_from_txt(path)
    elif path.lower().endswith("docx"):
        return extract_from_docx(path)
    else:
        return extract_from_other_types(path)


def extract_all(zip_path:str , db_path:str , temp_path:str) -> None:

    if os.path.exists(temp_path):
        for f in glob.glob(temp_path + "/*"):
            os.remove(f)
    else:
        os.makedirs(temp_path)

    with zipfile.ZipFile(zipfile) as z:
        z.extractall(temp_path)    

    for f in glob.glob(temp_path + "/*"):
        pass

    