# AI-Powered Chatbot for University Student Support

A Python and Streamlit student-support chatbot powered by the Google Gemini API. It retrieves relevant entries from a university FAQ knowledge base and asks Gemini to produce a concise, source-aware response.

## Features

- Chat interface built with Streamlit.
- Gemini API integration using the official `google-genai` Python SDK.
- Lightweight keyword-based knowledge retrieval.
- Knowledge-base grounding to reduce unsupported university-specific answers.
- Source references and suggested next steps in responses.
- Sample FAQ entries for admissions, fees, examinations, attendance, scholarships, hostel, library, placements, and campus services.
- API key stored in an environment file rather than in source code.

## Project Structure

```text
ai_university_student_support_chatbot/
├── app.py
├── retrieval.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── data/
    └── university_faq.json
```

## Requirements

- Python 3.10 or newer
- A Google Gemini API key
- Internet connection for Gemini API requests

## Setup and Run

### 1. Download or clone the project

```bash
git clone <your-github-repository-url>
cd ai_university_student_support_chatbot
```

Or extract the ZIP file and open the project folder in VS Code.

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

1. Get an API key from [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Copy `.env.example` and rename the copy to `.env`.
3. Open `.env` and replace the placeholder with your key:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Never upload `.env` or expose your API key publicly. The `.gitignore` file excludes it from Git.

### 5. Start the application

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal. Open that URL in your browser.

## Customising the Knowledge Base

Edit `data/university_faq.json` and add or update entries using this structure:

```json
{
  "category": "Examinations",
  "question": "Where can I find the examination timetable?",
  "answer": "Check the latest official examination notice.",
  "source": "Official examination notice, section or URL",
  "keywords": ["exam", "timetable", "schedule"]
}
```

Use verified, current university documents. Replace the sample guidance and source placeholders with approved institutional information before real student use.

## How It Works

1. A student enters a question in the Streamlit chat interface.
2. The retrieval module ranks FAQ entries using keyword overlap.
3. The most relevant entries are supplied to Gemini as context.
4. Gemini is instructed to answer only from the supplied context and avoid inventing university-specific facts.
5. The response is shown in the chat interface with source and next-step guidance.

## Important Notes

- The included FAQ data is generic sample content, not verified policy.
- The retriever is a simple keyword-based baseline. It is not a vector database or full semantic RAG implementation.
- Gemini responses can still be incorrect. Verify deadlines, fees, regulations, and other important information with official university notices or staff.
- Do not enter passwords, OTPs, or unnecessary personal or sensitive student information.
- This chatbot provides guidance only. It does not make official decisions, approve requests, or modify student records.

## Possible Future Enhancements

- PDF ingestion for official handbooks and circulars.
- Embedding-based semantic retrieval and a vector database.
- Secure student login and authorised personalised assistance.
- Hindi and other regional-language support.
- Voice interaction.
- University portal and messaging-platform integration.
- Feedback collection and analytics for unanswered queries.

## References

- [Google Gemini API documentation](https://ai.google.dev/gemini-api/docs)
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai)
- [Streamlit documentation](https://docs.streamlit.io/)
- [Python documentation](https://docs.python.org/3/)