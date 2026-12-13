import streamlit as st
import time
from main import *

st.header("AI Document Analyzer")

st.image("main.png")

st.write("---")

st.markdown("### welcome to AI Document Analyzer, upload your documents as zip and feel free to ask any questions about it\n")
st.write("first extract raw data from you files and then process them and ask your question")

zip_path = st.text_input("Enter Your Zipfile Path:")

if zip_path:
    with st.spinner("Initializing And Extracting Raw Data...", show_time=True):
        initialize_and_extract_raw_data(zip_path)
    st.success("Done!")

st.write("---")

button = st.button("Process Raw Data")

if button:
    with st.spinner("Processing Raw Data...", show_time=True):
        process_raw_data()
    st.success("Done!")

st.write("---")

question = st.text_input("Ask Your Question")

if question:
    with st.spinner("ٌWaiting For Response...", show_time=True):
        st.write(ask_question(question),)
        st.success("Done!")


