from raw_data_extraction.raw_data_extract import extract_all
from data_processing.data_process import *
from llm_api.llm_api import *
import glob
import json

db_path = "data.db"
raw_data_db_path = "db_raw"
temp_path = "temp"
zip_path = "docs.zip"


def initialize_and_extract_raw_data():

    extract_all(zip_path , raw_data_db_path , temp_path)
    db_initialize(db_path)


def process_raw_data(): 

    with open("prompt.txt" , encoding="utf-8") as p:
        base_prompt = p.read()

    for j in glob.glob(raw_data_db_path + "/*"):

        with open(j,"r",encoding="utf-8") as f:
            data = json.load(f)

        if data["processed"] is False:

            prompt = base_prompt + "اسامی افراد:\n" + str(names(db_path)) + "\nمتن فایل:\n" + data["data"]

            add_to_db(ask_llm(prompt,10),db_path)

            data["processed"] = True

            with open(j , "w", encoding="utf-8") as f:
                json.dump(data , f,ensure_ascii=False)

            print(f"{j} processed")

        else:

            print(f"file {j} already processed")

def ask_question(question):
        
    with open("extract_names_prompt.txt" , encoding="utf-8") as p:
        extract_name_prompt = p.read()

    extract_name_prompt += "اسامی:\n\n" + str(names(db_path)) + "\nمتن:\n" + question

    entities = json.loads(ask_llm(extract_name_prompt,10))

    with open("question_prompt.txt" , encoding="utf-8") as p:
        question_prompt = p.read()

    question_prompt += "\n\n اطلاعات: \n"

    for n in entities["names"]:
        question_prompt += str(entity_info(db_path,n)) + "\n"

    question_prompt += "سوال: \n" + question

    return ask_llm(question_prompt)



