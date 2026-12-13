from raw_data_extraction.raw_data_extract import extract_all
from data_processing.data_process import *
from llm_api.llm_api import *

extract_all("docs.zip" , "db_raw" , "temp")

db_initialize("data.db")
