import os
import zipfile
import glob

def extract_data(zip_path , db_path , temp_path):

    old_files = glob.glob(temp_path + "/*")
    for f in old_files:
        os.remove(f)

    with zipfile.ZipFile(zipfile) as z:
        z.extractall(temp_path)    