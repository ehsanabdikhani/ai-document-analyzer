import os
import zipfile
import glob
from docx import Document
import hashlib
import json

from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions , TesseractCliOcrOptions , OcrMode

pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = True            
pipeline_options.ocr_options = TesseractCliOcrOptions(
    lang=["fas", "eng"],
    tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe",
    force_full_page_ocr=True,
)

converter = DocumentConverter(format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)})
hash_set = set()


def sha1_file(path:str) -> str:
    return hashlib.sha1(open(path, "rb").read()).hexdigest()



def extract_from_txt(path:str) -> str:
    
    try:
        with open(path , encoding="utf-8") as f:
            return f.read()
    
    except Exception as e:
        print(f"failed to process {path} : {e}")
        return ""

def extract_from_docx(path:str) -> str:

    try:
        text = ""
        temp = Document(path)

        for para in temp.paragraphs:
            text += (para.text + "\n")
        
        return text
    
    except Exception as e:
            print(f"failed to process {path} : {e}")
            return ""
    


def extract_from_other_types(path:str) -> str:

    try:
        result = converter.convert(path)
        return result.document.export_to_markdown()
    
    except Exception as e:
        print(f"failed to process {path} : {e}")
        return ""

def extract_data(path:str) -> str:

    if path.lower().endswith("txt"):
        return extract_from_txt(path)
    elif path.lower().endswith("docx"):
        return extract_from_docx(path)
    else:
        return extract_from_other_types(path)


def extract_all(zip_path:str , db_path:str , temp_path:str) -> None:

    if not os.path.exists(db_path):
        os.makedirs(db_path)

    for f in os.listdir(db_path):
        hash_set.add(f.split(".")[0]) # adding current processed file hashes to set

    if os.path.exists(temp_path):
        for f in glob.glob(temp_path + "/*"):
            os.remove(f)
    else:
        os.makedirs(temp_path)

    with zipfile.ZipFile(zip_path) as z:
        z.extractall(temp_path)    

    for f in glob.glob(temp_path + "/*"):

        hash = sha1_file(f)

        if hash in hash_set:
            print("file data already extracted.")
            continue

        else:
            data = extract_data(f)
            json_data = {
                "file" : f,
                "data" : data,
                "processed" : False
            }

            with open(db_path + "/" + hash + ".json" , "w", encoding="utf-8") as j:
                json.dump(json_data , j,ensure_ascii=False)


extract_all("C:/User_Files/ai-document-analyzer/docs.zip" , "db_raw" , "temp")