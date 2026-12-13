import streamlit as st
import time
from main import *

st.header("AI Document Analyzer")

st.write("---")

st.markdown("### welcome to AI Document Analyzer, upload your documents as zip and feel free to ask any questions about it\n")
st.write("first extract raw data from you files and then process them and ask your question")

zip_path = st.text_input("Enter Your Zipfile Path:")

if zip_path:
    with st.spinner("initializing and extracting raw data...", show_time=True):
        initialize_and_extract_raw_data(zip_path)
    st.success("Done!")

