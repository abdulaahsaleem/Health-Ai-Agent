import streamlit as st
from backend.app.processors.pdf_processor import extract_text_from_pdf
from backend.app.llm_engine import get_ai_response

# 1. Page Configuration & CSS (Background wahi purana)
st.set_page_config(page_title="Health AI Agent", page_icon="🏥", layout="wide")
st.markdown("""
    <style>
    .stApp { background-color: #1a1c24 !important; }
    section[data-testid="stSidebar"] { background-color: #0F172A !important; }
    .stMarkdown p, .stMarkdown li { color: #FFFFFF !important; font-weight: 500; }
    .info-card {
        background-color: #262933; border: 1px solid #3f4452;
        padding: 15px; border-radius: 12px; text-align: center; color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Sidebar for Uploads
with st.sidebar:
    st.markdown("## 🏥 Health AI Agent")
    uploaded_file = st.file_uploader("Upload PDF Report", type=["pdf"])
    report_text = ""
    if uploaded_file:
        report_text = extract_text_from_pdf(uploaded_file)
        st.success("Report Read Successfully!")
    if st.button("Clear History"):
        st.session_state.messages = []
        st.rerun()

# 3. Main Dashboard UI
st.markdown("<h1 style='color: white;'>🏥 AI Healthcare Dashboard</h1>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1: st.markdown("<div class='info-card'>🔍 AI Diagnosis</div>", unsafe_allow_html=True)
with c2: st.markdown("<div class='info-card'>🎙️ AI Assistance</div>", unsafe_allow_html=True)
with c3: st.markdown("<div class='info-card'>📂 Records</div>", unsafe_allow_html=True)

# 4. Chat Interface
if "messages" not in st.session_state: st.session_state.messages = []
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]): st.markdown(msg["content"])

if prompt := st.chat_input("Ask about your health or report..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"): st.markdown(prompt)
    
    with st.chat_message("assistant"):
        full_input = f"Report Data: {report_text}\n\nUser Question: {prompt}" if report_text else prompt
        response = get_ai_response(full_input)
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})