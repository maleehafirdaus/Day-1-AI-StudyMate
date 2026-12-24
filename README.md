# 📚 AI StudyMate

AI StudyMate is a source-backed document Q&A and learning companion web application built with **Python**, **Streamlit**, **PyMuPDF (`fitz`)**, and the **Google Gemini API (`google-genai`)**. Students can upload study PDFs, inspect extracted text page by page, ask grounded questions with page citations, generate summaries, practice quizzes, and track learning progress.

---

## 🚀 Project Progress

### Day 1 — Setup, Gemini API Test & PDF Extraction
- Set up the Python virtual environment (`venv`) on Windows.
- Configured `.gitignore` to exclude `venv/`, `.env`, and `__pycache__/`.
- Secured the `GEMINI_API_KEY` locally using a `.env` file via `python-dotenv`.
- Verified Gemini API connectivity using `test_ai.py` (`gemini-3.5-flash-lite`).
- Built initial Streamlit PDF upload and page-wise text extraction using **PyMuPDF (`fitz`)** with page numbers preserved.

### Session 3 — Full Streamlit Frontend UI
Built the complete frontend layout in `app.py` strictly using **Streamlit** with placeholder/dummy data, ready for backend RAG integration:
1. **Sidebar (PDF Upload):** PDF file uploader, **Process Document** button, document status indicator showing the uploaded file name and total page count, and page-wise text extraction using PyMuPDF.
2. **Chat Q&A Tab:** Clean chat interface with a dedicated **Source Reference** citation box displaying the document name and page number (strictly grounded in the uploaded PDF; flags unavailable information instead of guessing).
3. **Summary Tab:** Button to generate and display key takeaways and quick revision points from the uploaded notes (placeholder output).
4. **Quiz Tab:** Interactive multiple-choice quiz layout with a **Generate Quiz** button, **Submit Quiz** form, and score display area.
5. **Progress Dashboard Tab:** Metrics and table showing topics covered, quiz scores, and weak areas to revise (dummy data).

---

## 🛠️ Tech Stack
- **Frontend:** Streamlit
- **PDF Processing:** PyMuPDF (`fitz`)
- **AI / LLM:** Google GenAI (`google-genai` — `gemini-3.5-flash-lite`)
- **Environment Management:** `python-dotenv`, Python `venv`
- **Version Control:** Git & GitHub

---

## 📂 Project Structure
```text
Day-1-AI-StudyMate/
├── app.py              # Full Streamlit frontend UI (Day 1 + Session 3)
├── test_ai.py          # Gemini API connectivity test script
├── .env                # Local API key (excluded from Git via .gitignore)
├── .gitignore          # Ignores venv/, .env, __pycache__/
└── README.md           # Project documentation
