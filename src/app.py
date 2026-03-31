import streamlit as st
from analyzer import analyze_document

st.title("📊 Financial AI Analyzer")

uploaded_file = st.file_uploader("Upload Financial Report", type=["txt"])

if uploaded_file:
    with open("data/temp.txt", "wb") as f:
        f.write(uploaded_file.read())

    summary, keywords = analyze_document("data/temp.txt")

    st.subheader("Summary")
    for s in summary:
        st.write(s)

    st.subheader("Keywords")
    st.write(keywords)
