import json
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai

from retrieval import retrieve_context

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "university_faq.json"

load_dotenv()

st.set_page_config(
    page_title="University Student Support Chatbot",
    page_icon="🎓",
    layout="centered",
)

st.title("🎓 AI-Powered University Student Support")
st.caption("Ask about admissions, fees, examinations, academics, hostel, library, scholarships, or placements.")

api_key = os.getenv("GEMINI_API_KEY", "").strip()
model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()


@st.cache_data
def load_knowledge_base():
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


knowledge_base = load_knowledge_base()

if not api_key:
    st.warning(
        "Gemini API key not found. Add GEMINI_API_KEY to your .env file. "
        "You can still explore the sample knowledge-base entries below."
    )
else:
    st.success(f"Gemini is configured (model: {model_name}).")

with st.expander("Topics covered in the sample knowledge base"):
    for item in knowledge_base:
        st.markdown(f"- **{item['category']}** — {item['question']}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your university-related question...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        if not api_key:
            answer = (
                "Gemini is not configured yet. Please add your API key to the `.env` file "
                "and restart the app. The sample knowledge base is available in "
                "`data/university_faq.json`."
            )
            st.markdown(answer)
        else:
            try:
                context_items = retrieve_context(question, knowledge_base, top_k=4)
                if context_items:
                    context = "\n\n".join(
                        f"Category: {item['category']}\n"
                        f"Question: {item['question']}\n"
                        f"Approved information: {item['answer']}\n"
                        f"Source: {item['source']}"
                        for item in context_items
                    )
                else:
                    context = "No relevant approved knowledge-base entries were found."

                prompt = f"""
You are a university student-support assistant.

Rules:
1. Answer using only the approved knowledge-base context below.
2. Do not invent university-specific dates, fees, rules, contacts, or procedures.
3. If the context does not contain the answer, clearly say that you cannot confirm it
   from the available information and direct the student to the relevant university office.
4. Be polite, concise, and easy to understand.
5. Include source references when available.
6. Do not make official decisions, approve requests, or claim to access student records.
7. Do not request passwords, OTPs, or unnecessary sensitive personal information.

Approved knowledge-base context:
{context}

Student question:
{question}

Respond with:
- Answer
- Source
- Suggested next step
"""
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )
                answer = (response.text or "").strip()
                if not answer:
                    answer = (
                        "I could not generate a response. Please try again or contact "
                        "the relevant university office."
                    )
                st.markdown(answer)

            except Exception as exc:
                answer = (
                    "Sorry, I could not connect to Gemini or generate a response. "
                    "Check your API key, internet connection, model name, and API quota. "
                    f"\n\nTechnical detail: `{type(exc).__name__}: {exc}`"
                )
                st.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

if st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()

st.divider()
st.caption(
    "Important: This is a student-support assistant, not an official university decision system. "
    "Verify deadlines, fees, and high-stakes matters using current official notices or university staff."
)
