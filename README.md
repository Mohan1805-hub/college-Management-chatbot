# 🎓 College Management Chatbot

A simple chatbot built with **LangChain**, **Ollama (Llama3)**, and **Streamlit** that answers student-related queries by combining structured SQL lookups with LLM-powered conversational responses.

## 📌 Features

- **Fee Status Lookup** – Ask about students with pending fees, pulled directly from the database.
- **Attendance Lookup** – Ask for a specific student's attendance percentage by name.
- **General Q&A** – Any other question is passed to a local LLM (Llama3 via Ollama) for a conversational response.
- **Simple Web UI** – Built with Streamlit for quick, interactive use.

## 🗂️ Project Structure

## 🧱 Database Schema

**Table: `students`**

| Column       | Type    | Description                  |
|--------------|---------|-------------------------------|
| id           | INTEGER | Primary key                  |
| name         | TEXT    | Student name                 |
| department   | TEXT    | Department (e.g. CSE, ECE)   |
| semester     | INTEGER | Current semester              |
| cgpa         | REAL    | CGPA                          |
| attendance   | REAL    | Attendance percentage         |
| fee_status   | TEXT    | 'Paid' or 'Pending'           |

## ⚙️ Tech Stack

- **Frontend:** Streamlit
- **LLM:** Llama3 (via Ollama, local inference)
- **Orchestration:** LangChain (`langchain_ollama`)
- **Database:** SQLite

## 🚀 How It Works

1. User submits a question through the Streamlit UI.
2. `chatbot.py` checks the question for keywords:
   - Contains **"pending fees"** → queries the DB for students with `fee_status='Pending'`.
   - Contains **"attendance"** → extracts the student's name from the question and queries their attendance.
   - Otherwise → forwards the question to the local Llama3 model via LangChain for a general response.
3. The answer is displayed back in the Streamlit app.

## 🛠️ Setup & Installation

### Prerequisites
- Python 3.9+
- [Ollama](https://ollama.com/) installed locally with the `llama3` model pulled:
```bash
  ollama pull llama3
```

### Installation

```bash
git clone https://github.com/<your-username>/college-management-chatbot.git
cd college-management-chatbot
pip install streamlit langchain_ollama
```

### Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## 💬 Example Queries

- `"Show me students with pending fees"`
- `"What is the attendance of Rahul"`
- `"Explain what CGPA means"` *(falls back to the LLM)*

## 🔮 Future Improvements

- Use NLP-based intent detection instead of keyword matching
- Support more query types (CGPA, department-wise stats, semester-wise filters)
- Add authentication for admin vs student access
- Move from local SQLite to a cloud-hosted DB for scalability
- Improve name-matching in attendance queries (currently relies on exact match of the last word in the question)

## 📄 License

This project is open-source and available under the MIT License.
