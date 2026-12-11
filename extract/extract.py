import os
import zipfile
import glob

def extract_from_txt(path:str) -> str:
    with open(path) as f:
        return f.read()

def extract_data(path:str) -> str:

    if path.lower().endswith("txt"):
        pass
    elif path.lower().endswith("docx"):
        pass
    else:
        pass

def extract_all(zip_path:str , db_path:str , temp_path:str) -> None:

    old_files = glob.glob(temp_path + "/*")
    for f in old_files:
        os.remove(f)

    with zipfile.ZipFile(zipfile) as z:
        z.extractall(temp_path)    

    