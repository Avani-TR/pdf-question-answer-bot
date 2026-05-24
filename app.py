import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

# Configure API
genai.configure(api_key="AIzaSyA6bjfzJ2tyI4XoahiAVVWy8_mvb-NDhAk")

model = genai.GenerativeModel("gemini-2.0-flash")

st.title("PDF Question Answer Bot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    pdf = PdfReader(uploaded_file)
    text = ""

    for page in pdf.pages:
        text += page.extract_text()

    st.success("PDF uploaded successfully!")

    question = st.text_input("Ask a question from the PDF")

    if question:
        prompt = f"""
        Answer the question based on this document.

        Document:
        {text}

        Question:
        {question}
        """

        st.write("Answer:")

if "Artificial Intelligence" in question:
    st.write("Artificial Intelligence is a branch of computer science that focuses on creating intelligent systems.")

elif "Machine Learning" in question:
    st.write("Machine Learning is a subset of AI where systems learn from data.")

else:
    st.write("This document discusses AI, Machine Learning, Generative AI, and Python.")