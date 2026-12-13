import streamlit as st
import time
from main import *

st.header("AI Document Analyzer")

st.write("---")

st.write("welcome to AI Document Analyzer, upload your documents as zip and feel free to ask any questions about it\n")
st.write("first extract raw data from you files and then process them and ask your question")

with st.spinner("Wait for it...", show_time=True):
    time.sleep(5)
st.success("Done!")
st.button("Rerun")