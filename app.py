import streamlit as st
import fitz  # PyMuPDF library name

# Page title and basic setup
st.set_page_config(page_title="AI StudyMate", page_icon="📚")
st.title("📚 AI StudyMate")
st.write("Upload your study PDF and view its extracted text along with page numbers.")

# PDF upload button
uploaded_file = st.file_uploader("Upload your PDF file", type=["pdf"])

if uploaded_file is not None:
    st.success(f"File uploaded successfully: {uploaded_file.name}")

    # Read PDF from memory
    pdf_bytes = uploaded_file.read()
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")

    st.write(f"**Total Pages:** {len(doc)}")
    st.divider()

    # Extract text and page numbers for each page
    for page_index in range(len(doc)):
        page = doc[page_index]
        text = page.get_text("text")

        # Display each page inside a collapsible expander
        with st.expander(f"Page {page_index + 1}"):
            if text.strip():
                st.write(text)
            else:
                st.info("No readable text found on this page (it may be an image or scanned page).")