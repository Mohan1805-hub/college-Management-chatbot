from langchain_ollama import ChatOllama
import sqlite3

llm = ChatOllama(model="llama3")

def ask_question(question):

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    if "pending fees" in question.lower():
        cursor.execute(
            "SELECT name FROM students WHERE fee_status='Pending'"
        )
        result = cursor.fetchall()
        conn.close()
        return str(result)

    elif "attendance" in question.lower():
        name = question.split()[-1]

        cursor.execute(
            "SELECT attendance FROM students WHERE name=?",
            (name,)
        )
        result = cursor.fetchone()
        conn.close()

        if result:
            return f"{name}'s attendance is {result[0]}%"
        else:
            return "Student not found"

    conn.close()
    return llm.invoke(question).content