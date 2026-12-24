import streamlit as st
import fitz  # PyMuPDF

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚",
    layout="wide"
)

# -----------------------------
# Session State Initialization
# -----------------------------
if "processed_file" not in st.session_state:
    st.session_state.processed_file = None

if "page_count" not in st.session_state:
    st.session_state.page_count = 0

if "extracted_pages" not in st.session_state:
    st.session_state.extracted_pages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "Hi! Upload and process your study PDF from the sidebar, then ask me anything about it.",
            "source": None
        }
    ]

if "summary_generated" not in st.session_state:
    st.session_state.summary_generated = False

if "quiz_generated" not in st.session_state:
    st.session_state.quiz_generated = False

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = None

# -----------------------------
# Sample Dummy Data
# -----------------------------
SAMPLE_QUIZ = [
    {
        "question": "1. What is the primary goal of AI StudyMate's grounded Q&A?",
        "options": [
            "Answer using general internet knowledge",
            "Answer strictly from the uploaded PDF with page citations",
            "Rewrite the entire textbook automatically",
            "Replace PDF files with audio only"
        ],
        "answer": "Answer strictly from the uploaded PDF with page citations",
        "topic": "Grounded Q&A"
    },
    {
        "question": "2. Which library extracts text and page numbers from PDFs in this project?",
        "options": ["Pandas", "PyMuPDF (fitz)", "Matplotlib", "SQLite"],
        "answer": "PyMuPDF (fitz)",
        "topic": "PDF Processing"
    },
    {
        "question": "3. What should AI StudyMate do if the answer is NOT in the uploaded PDF?",
        "options": [
            "Guess the most likely answer",
            "Search random web pages",
            "Clearly state that the information is not available in the PDF",
            "Ignore the question completely"
        ],
        "answer": "Clearly state that the information is not available in the PDF",
        "topic": "Hallucination Prevention"
    }
]

# -----------------------------
# 1. Sidebar — PDF Upload
# -----------------------------
with st.sidebar:
    st.header("📄 Document Upload")
    st.write("Upload your study material to get started.")

    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    process_btn = st.button("Process Document", type="primary", use_container_width=True)

    if process_btn:
        if uploaded_file is not None:
            pdf_bytes = uploaded_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")

            pages = []
            for idx in range(len(doc)):
                pages.append({
                    "page_number": idx + 1,
                    "text": doc[idx].get_text("text")
                })

            st.session_state.processed_file = uploaded_file.name
            st.session_state.page_count = len(doc)
            st.session_state.extracted_pages = pages
            st.success("Document processed successfully!")
        else:
            st.warning("Please upload a PDF file first.")

    st.divider()
    st.subheader("Document Status")
    if st.session_state.processed_file:
        st.success(f"**Uploaded:** {st.session_state.processed_file}")
        st.caption(f"Total Pages: {st.session_state.page_count}")
    else:
        st.info("No document processed yet.")

# -----------------------------
# Main Header & Tabs
# -----------------------------
st.title("📚 AI StudyMate")
st.caption("Source-backed Document Q&A & Learning Companion")

tab_chat, tab_summary, tab_quiz, tab_progress = st.tabs([
    "💬 Chat Q&A",
    "📝 Summary",
    "❓ Quiz",
    "📊 Progress Dashboard"
])

# -----------------------------
# 2. Chat Q&A Tab
# -----------------------------
with tab_chat:
    st.subheader("Ask Questions from Your PDF")
    st.caption("Note: Answers must come strictly from the uploaded PDF. Unsupported questions will be flagged.")

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if msg.get("source"):
                st.info(f"📌 **Source Reference:** {msg['source']}")

    user_question = st.chat_input("Ask a question about your uploaded PDF...")

    if user_question:
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_question,
            "source": None
        })

        if st.session_state.processed_file:
            dummy_answer = (
                f"This is a placeholder answer for: **'{user_question}'**. "
                "Once the RAG backend is connected, this response will be generated strictly "
                "from the retrieved passages of your uploaded PDF."
            )
            dummy_source = f"{st.session_state.processed_file} — Page 1 (Placeholder Citation)"
        else:
            dummy_answer = (
                "I could not find this information because no PDF has been processed yet. "
                "Please upload and process a PDF in the sidebar."
            )
            dummy_source = "No source document available"

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": dummy_answer,
            "source": dummy_source
        })
        st.rerun()

# -----------------------------
# 3. Summary Tab
# -----------------------------
with tab_summary:
    st.subheader("Generate Study Summary")
    st.write("Get topic-wise summaries and quick revision points from your uploaded notes.")

    if st.button("Generate Summary", type="primary"):
        st.session_state.summary_generated = True

    if st.session_state.summary_generated:
        if st.session_state.processed_file:
            st.success(f"Summary generated for **{st.session_state.processed_file}** (Sample Output)")
            st.markdown("""
            **Key Takeaways (Placeholder)**
            * **Core Concept:** Overview of the main definitions and objectives covered in the uploaded document.
            * **Important Processes:** Step-by-step workflow extracted from the core sections.
            * **Quick Revision Points:** High-priority terms and exam-focused highlights.
            """)
        else:
            st.warning("Please upload and process a PDF first. Showing placeholder preview:")
            st.info("Upload a PDF from the sidebar to generate a document-specific summary.")

# -----------------------------
# 4. Quiz Tab
# -----------------------------
with tab_quiz:
    st.subheader("Practice Quiz & MCQs")
    st.write("Test your understanding with auto-generated multiple-choice questions.")

    if st.button("Generate Quiz", type="primary"):
        st.session_state.quiz_generated = True
        st.session_state.quiz_score = None

    if st.session_state.quiz_generated:
        with st.form("quiz_form"):
            user_answers = {}
            for i, q in enumerate(SAMPLE_QUIZ):
                st.write(f"**{q['question']}**")
                user_answers[i] = st.radio(
                    f"Select an answer for Q{i+1}:",
                    q["options"],
                    key=f"quiz_q_{i}",
                    index=None
                )
                st.divider()

            submitted = st.form_submit_button("Submit Quiz")

        if submitted:
            score = 0
            for i, q in enumerate(SAMPLE_QUIZ):
                if user_answers[i] == q["answer"]:
                    score += 1
            st.session_state.quiz_score = score

        if st.session_state.quiz_score is not None:
            total = len(SAMPLE_QUIZ)
            st.success(f"🎯 **Your Score:** {st.session_state.quiz_score} / {total}")

# -----------------------------
# 5. Progress Dashboard Tab
# -----------------------------
with tab_progress:
    st.subheader("Learning Progress Dashboard")
    st.caption("Showing sample/dummy data for frontend demonstration.")

    col1, col2, col3 = st.columns(3)
    col1.metric("Topics Covered", "6 / 10")
    col2.metric("Average Quiz Score", "78%")
    col3.metric("Weak Areas", "2 Topics")

    st.divider()

    st.write("**Topic-Wise Performance (Dummy Data)**")
    progress_data = [
        {"Topic": "PDF Processing", "Status": "Completed", "Quiz Score": "90%"},
        {"Topic": "Grounded Q&A", "Status": "Completed", "Quiz Score": "85%"},
        {"Topic": "Prompt Engineering", "Status": "In Progress", "Quiz Score": "70%"},
        {"Topic": "Vector Embeddings", "Status": "Needs Revision", "Quiz Score": "55%"},
        {"Topic": "RAG Evaluation", "Status": "Needs Revision", "Quiz Score": "60%"},
    ]
    st.dataframe(progress_data, use_container_width=True, hide_index=True)

    st.warning("**Weak Areas to Revise:** Vector Embeddings (55%), RAG Evaluation (60%)")