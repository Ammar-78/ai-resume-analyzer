import streamlit as st
import pypdf
import json
import re
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Page configuration for a wide, immersive layout
st.set_page_config(
    page_title="AI ATS Resume Optimizer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- PROFESSIONAL & STUNNING CSS (Dark Luxury Tech Theme) ---
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    /* Global Typography & Background Override */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    .stApp {
        background: radial-gradient(circle at top right, #1e1b4b 0%, #0f172a 100%) !important;
        color: #f8fafc !important;
    }

    /* Main Container Cards */
    .header-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.75) 0%, rgba(15, 23, 42, 0.9) 100%);
        backdrop-filter: blur(16px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 2.5rem;
        margin-bottom: 2rem;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.3);
        text-align: center;
    }

    .main-title {
        background: linear-gradient(135deg, #a855f7 0%, #6366f1 50%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        margin: 0;
        letter-spacing: -0.05em;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 1.15rem;
        font-weight: 400;
        margin-top: 0.75rem;
    }

    /* Styled Input Containers */
    div[data-testid="stFileUploader"], div[data-testid="stTextArea"] {
        background: rgba(30, 41, 59, 0.4) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 16px !important;
        padding: 1.5rem !important;
        backdrop-filter: blur(8px);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        transition: border-color 0.3s ease;
    }
    
    div[data-testid="stFileUploader"]:hover, div[data-testid="stTextArea"]:hover {
        border-color: rgba(99, 102, 241, 0.4) !important;
    }

    /* Sidebar Styling Override */
    [data-testid="stSidebar"] {
        background-color: #090d16 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown h2, [data-testid="stSidebar"] .stMarkdown h3 {
        color: #ffffff;
        font-weight: 700;
    }

    /* Action Buttons */
    div.stButton > button {
        background: linear-gradient(90deg, #6366f1 0%, #a855f7 100%) !important;
        color: white !important;
        border: none !important;
        padding: 0.9rem 2rem !important;
        font-weight: 700 !important;
        font-size: 1.05rem !important;
        border-radius: 12px !important;
        box-shadow: 0 4px 14px 0 rgba(99, 102, 241, 0.4) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        width: 100% !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-top: 1rem;
    }
    
    div.stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px 0 rgba(168, 85, 247, 0.5) !important;
        color: white !important;
    }
    
    div.stButton > button:active {
        transform: translateY(1px) !important;
    }

    /* Custom Metrics Styling */
    .custom-metric-container {
        display: flex;
        justify-content: space-between;
        gap: 1.5rem;
        margin: 2rem 0;
        flex-wrap: wrap;
    }
    
    .custom-metric-card {
        flex: 1;
        min-width: 250px;
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 1.75rem;
        text-align: center;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
        position: relative;
        overflow: hidden;
        backdrop-filter: blur(12px);
    }
    
    .custom-metric-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; width: 100%; height: 4px;
    }
    
    .metric-blue::before { background: linear-gradient(90deg, #3b82f6, #60a5fa); }
    .metric-purple::before { background: linear-gradient(90deg, #8b5cf6, #a78bfa); }
    .metric-rose::before { background: linear-gradient(90deg, #ec4899, #f472b6); }

    .custom-metric-val {
        font-size: 2.5rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 0.25rem;
    }
    
    .custom-metric-lbl {
        font-size: 0.85rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        font-weight: 600;
    }

    /* Progress bar */
    .custom-progress-container {
        width: 100%;
        background: rgba(255, 255, 255, 0.08);
        border-radius: 999px;
        height: 8px;
        margin-top: 1rem;
        position: relative;
        overflow: hidden;
    }
    
    .custom-progress-bar {
        height: 100%;
        border-radius: 999px;
        transition: width 1.2s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Tab Custom Styling */
    div[data-baseweb="tab-list"] {
        background-color: transparent !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
        gap: 2rem !important;
    }
    
    div[data-baseweb="tab"] {
        background-color: transparent !important;
        color: #94a3b8 !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 1rem 0.5rem !important;
        transition: all 0.3s !important;
        border-bottom: 2px solid transparent !important;
    }
    
    div[data-baseweb="tab"]:hover {
        color: #ffffff !important;
    }
    
    div[data-baseweb="tab"][aria-selected="true"] {
        color: #a855f7 !important;
        border-bottom: 2px solid #a855f7 !important;
    }

    /* Pill Badges for Keywords */
    .keyword-pill {
        display: inline-block;
        background: rgba(244, 63, 94, 0.12);
        color: #fda4af;
        padding: 0.4rem 1rem;
        border-radius: 9999px;
        margin: 0.3rem;
        font-size: 0.9rem;
        font-weight: 600;
        border: 1px solid rgba(244, 63, 94, 0.3);
        transition: all 0.2s ease;
    }
    
    .keyword-pill:hover {
        background: rgba(244, 63, 94, 0.25);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(244, 63, 94, 0.15);
    }

    /* Cards / Critique Box */
    .critique-box {
        background: rgba(99, 102, 241, 0.06);
        border-left: 4px solid #6366f1;
        padding: 1.5rem;
        border-radius: 0 16px 16px 0;
        color: #cbd5e1;
        font-size: 1rem;
        line-height: 1.7;
        margin-bottom: 2rem;
        border-top: 1px solid rgba(99, 102, 241, 0.1);
        border-right: 1px solid rgba(99, 102, 241, 0.1);
        border-bottom: 1px solid rgba(99, 102, 241, 0.1);
    }

    .strength-card {
        background: rgba(16, 185, 129, 0.06) !important;
        border-left: 4px solid #10b981 !important;
        padding: 1.25rem !important;
        margin-bottom: 1rem !important;
        border-radius: 0 12px 12px 0 !important;
        color: #e2e8f0 !important;
        font-size: 0.95rem;
        border-top: 1px solid rgba(16, 185, 129, 0.1);
        border-right: 1px solid rgba(16, 185, 129, 0.1);
        border-bottom: 1px solid rgba(16, 185, 129, 0.1);
    }

    .rec-card {
        background: rgba(245, 158, 11, 0.06) !important;
        border-left: 4px solid #f59e0b !important;
        padding: 1.25rem !important;
        margin-bottom: 1rem !important;
        border-radius: 0 12px 12px 0 !important;
        color: #e2e8f0 !important;
        font-size: 0.95rem;
        border-top: 1px solid rgba(245, 158, 11, 0.1);
        border-right: 1px solid rgba(245, 158, 11, 0.1);
        border-bottom: 1px solid rgba(245, 158, 11, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# --- BACKEND LOGIC ---
def extract_text_from_pdf(file):
    try:
        reader = pypdf.PdfReader(file)
        return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    except Exception as e:
        raise ValueError(f"Could not read PDF file: {e}")

def parse_llm_json(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match: return json.loads(match.group())
    raise ValueError("Invalid JSON output structure from LLM.")

# --- CUSTOM DASHBOARD DRAWING ---
def draw_dashboard_metrics(match_pct, strength_count, missing_count):
    if match_pct >= 85:
        progress_color = "linear-gradient(90deg, #10b981, #34d399)" # Green gradient
    elif match_pct >= 55:
        progress_color = "linear-gradient(90deg, #f59e0b, #fbbf24)" # Amber gradient
    else:
        progress_color = "linear-gradient(90deg, #ef4444, #f87171)" # Red gradient
        
    html = f"""
    <div class="custom-metric-container">
        <div class="custom-metric-card metric-blue">
            <div class="custom-metric-val">{match_pct}%</div>
            <div class="custom-metric-lbl">ATS MATCH SCORE</div>
            <div class="custom-progress-container">
                <div class="custom-progress-bar" style="width: {match_pct}%; background: {progress_color};"></div>
            </div>
        </div>
        <div class="custom-metric-card metric-purple">
            <div class="custom-metric-val">{strength_count}</div>
            <div class="custom-metric-lbl">CORE STRENGTHS</div>
        </div>
        <div class="custom-metric-card metric-rose">
            <div class="custom-metric-val">{missing_count}</div>
            <div class="custom-metric-lbl">MISSING SKILLS</div>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- UI LAYOUT ---
# Styled Title Card
st.markdown("""
<div class="header-card">
    <h1 class="main-title">🎯 AI ATS Resume Optimizer</h1>
    <p class="subtitle">Validate your engineering or tech resume against job requisitions using deep intelligence.</p>
</div>
""", unsafe_allow_html=True)

# Sidebar Config
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=90)
    st.markdown("### Settings")
    default_key = os.getenv("GROQ_API_KEY", "")
    api_key = st.text_input("Groq API Key", value=default_key, type="password", help="Enter your Groq API console key.")
    model = st.selectbox("Select Model", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"], help="Use Llama 3.3 for the highest analytical accuracy.")
    st.info("Files are processed live and never stored.")

# Main Inputs
col_input1, col_input2 = st.columns(2)
with col_input1:
    resume = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
with col_input2:
    jd = st.text_area("Job Requisition Description", height=150, placeholder="Paste JD requirements, core duties, and skill criteria here...")

# Analysis Trigger
if st.button("Run ATS Optimization Profile", type="primary"):
    if not api_key or not resume or not jd:
        st.error("Please enter a valid Groq API Key, upload your PDF resume, and provide a job description.")
    else:
        with st.spinner("AI engine parsing profile and matching skills..."):
            try:
                llm = ChatGroq(model=model, api_key=api_key, temperature=0.1)
                text = extract_text_from_pdf(resume)
                
                system_prompt = (
                    "You are a highly analytical technical recruiter and ATS system. "
                    "Analyze the resume content against the job description. "
                    "Return ONLY a JSON object with keys: "
                    "jd_match_percentage (integer), missing_keywords (list of strings), "
                    "professional_summary (string), key_strengths (list of strings), "
                    "actionable_recommendations (list of strings)."
                )
                human_prompt = f"Resume Content:\n{text}\n\nJob Description Requisition:\n{jd}"
                
                response = llm.invoke([("system", system_prompt), ("human", human_prompt)])
                st.session_state.result = parse_llm_json(response.content)
            except Exception as e:
                st.error(f"Analysis failed: {e}")

# --- DISPLAY RESULTS ---
if "result" in st.session_state:
    res = st.session_state.result
    
    # Custom Styled Dashboard Metrics
    draw_dashboard_metrics(
        match_pct=res.get('jd_match_percentage', 0),
        strength_count=len(res.get('key_strengths', [])),
        missing_count=len(res.get('missing_keywords', []))
    )

    # Content Tabs
    tab1, tab2 = st.tabs(["📊 Evaluation & Action Plan", "🔍 Missing Keywords & Strengths"])
    
    with tab1:
        st.subheader("ATS Fit Assessment")
        st.markdown(f'<div class="critique-box">{res.get("professional_summary", "")}</div>', unsafe_allow_html=True)
        
        st.subheader("Recommended Action Plan")
        for rec in res.get('actionable_recommendations', []):
            st.markdown(f'<div class="rec-card">💡 {rec}</div>', unsafe_allow_html=True)

    with tab2:
        st.subheader("Missing Tech Keywords / Frameworks")
        keywords_html = "".join([f'<span class="keyword-pill">{kw}</span>' for kw in res.get('missing_keywords', [])])
        if keywords_html:
            st.markdown(keywords_html, unsafe_allow_html=True)
        else:
            st.write("Excellent alignment! No major missing skills identified.")
            
        st.subheader("Recognized Core Strengths")
        for s in res.get('key_strengths', []):
            st.markdown(f'<div class="strength-card">💪 {s}</div>', unsafe_allow_html=True)
