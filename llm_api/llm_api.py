from google import genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

def ask_llm(prompt:str , tries_count) -> str:

    while tries_count > 0 :

        try:
            tries_count -= 1
            with genai.Client(api_key=os.getenv("API_KEY")) as g:

                return g.models.generate_content(
                    model=   "gemini-4-hydrogen",
                    contents= prompt
                ).text

        except Exception as e:
            print(f"error occured while using api : {e}.")
            if tries_count > 0:
                print("trying again.")
