# 🎯 AI ATS Resume Optimizer

An AI-powered Applicant Tracking System (ATS) Resume Analyzer and Optimizer. This application helps job seekers evaluate their technical resumes against specific job descriptions to calculate alignment scores, identify missing keywords, highlight core strengths, and receive actionable, structured feedback.

Built with a premium dark tech UI using **Streamlit**, **LangChain**, and **Groq (Llama 3.3)**.

---

## ✨ Features

- **ATS Match Score**: Computes an alignment percentage and displays a custom glowing gradient progress bar.
- **Missing Keywords Extraction**: Pulls critical tech skills, frameworks, and domain vocabularies that are missing from the resume.
- **Core Strengths**: Highlights the candidate's existing strengths that align with the job requisition.
- **Actionable Critique**: Provides structured, constructive feedback and a step-by-step optimization plan.
- **Premium Dark UI**: Implemented with backdrop blur, custom CSS styling, dynamic responsive columns, and tabs.

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit (custom styled with CSS overrides)
- **AI Core**: LangChain
- **LLM Engine**: Groq API (`llama-3.3-70b-versatile` & `llama-3.1-8b-instant`)
- **PDF Parser**: pypdf

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed locally.
- A Groq API Key (obtainable from the [Groq Console](https://console.groq.com/)).

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Ammar-78/ai-resume-analyzer.git
   cd ai-resume-analyzer
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Create a `.env` file in the root directory to store your API key securely:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Running the App

Start the Streamlit development server:
```bash
streamlit run app.py
```

The app will launch and open in your default browser at `http://localhost:8501`. If it doesn't open automatically, click the link in your terminal.
