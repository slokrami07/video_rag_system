"""
AURA // AI Video Assistant & Meeting Intelligence Dashboard
Sleek, high-performance UI for Multimodal Video RAG.
"""
import streamlit as st
import os
import time
from dotenv import load_dotenv

from ui.styles import get_custom_css
from ui.components import (
    render_header,
    render_hud,
    render_title_banner,
    render_action_items,
    render_decisions_and_questions,
    render_export_bar,
)

from utils.audio_processor import process_start
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.rag_engine import build_rag_chain, ask_question

# Page Configuration
st.set_page_config(
    page_title="AURA // Video Intelligence RAG",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load Environment and Inject Custom Styles
load_dotenv()
st.markdown(get_custom_css(), unsafe_allow_html=True)

# Session State Initialization
if "pipeline_result" not in st.session_state:
    st.session_state["pipeline_result"] = None
if "rag_chain" not in st.session_state:
    st.session_state["rag_chain"] = None
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
if "is_processing" not in st.session_state:
    st.session_state["is_processing"] = False
if "current_step" not in st.session_state:
    st.session_state["current_step"] = 0

# Render App Header
render_header()

# Quick Cache Check for Existing Files
downloads_dir = "downloads"
cached_transcripts = []
if os.path.exists(downloads_dir):
    cached_transcripts = [f for f in os.listdir(downloads_dir) if f.endswith(".txt")]

# Ingestion Control Card
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="card-title">📹 Media Acquisition & Indexing</div>', unsafe_allow_html=True)

input_tab1, input_tab2, input_tab3 = st.tabs(["🔗 YouTube URL", "📁 Local File Upload", "📦 Cached Sessions"])

source_type = "url"
source_input = ""
selected_lang = "english"

with input_tab1:
    yt_url = st.text_input(
        "YouTube Video URL",
        placeholder="https://www.youtube.com/watch?v=...",
        value="https://youtu.be/9qix4oDB5aw" if "9qix4oDB5aw" in str(cached_transcripts) else "",
        key="yt_input",
    )
    col1, col2 = st.columns([3, 1])
    with col1:
        lang_choice_1 = st.selectbox("Audio Language Mode", ["English (Whisper Local)", "Hinglish (Sarvam STT)"], key="lang_1")
    with col2:
        st.write("")
        st.write("")
        run_btn_1 = st.button("🚀 Analyze Video", key="btn_yt")

with input_tab2:
    uploaded_file = st.file_uploader("Choose a video or audio file (MP4, MKV, MP3, WAV)", type=["mp4", "mkv", "mp3", "wav", "m4a"])
    col1, col2 = st.columns([3, 1])
    with col1:
        lang_choice_2 = st.selectbox("Audio Language Mode", ["English (Whisper Local)", "Hinglish (Sarvam STT)"], key="lang_2")
    with col2:
        st.write("")
        st.write("")
        run_btn_2 = st.button("🚀 Process Local File", key="btn_file")

with input_tab3:
    if cached_transcripts:
        selected_cached = st.selectbox("Select existing session transcript:", cached_transcripts)
        run_btn_3 = st.button("⚡ Load Cached Session Instantly", key="btn_cached")
    else:
        st.caption("No cached sessions found in `downloads/` directory.")
        run_btn_3 = False

st.markdown('</div>', unsafe_allow_html=True)

# Processing Logic
def execute_pipeline(source: str, language: str = "english", direct_transcript: str = None):
    hud_placeholder = st.empty()
    status_placeholder = st.empty()

    try:
        if direct_transcript:
            transcript = direct_transcript
            hud_placeholder.markdown(render_hud(3), unsafe_allow_html=True)
            status_placeholder.info("⚡ Loaded cached transcript. Synthesizing insights with Mistral AI...")
        else:
            hud_placeholder.markdown(render_hud(1), unsafe_allow_html=True)
            status_placeholder.info("⬇️ Step 1/4: Downloading / converting audio stream...")
            chunks = process_start(source)

            hud_placeholder.markdown(render_hud(2), unsafe_allow_html=True)
            status_placeholder.info(f"🎙️ Step 2/4: Transcribing {len(chunks)} audio chunk(s) with Whisper...")
            transcript = transcribe_all(chunks, language=language)

        hud_placeholder.markdown(render_hud(3), unsafe_allow_html=True)
        status_placeholder.info("🧠 Step 3/4: Generating Executive Summary & Action Insights with Mistral...")

        title = generate_title(transcript)
        time.sleep(1)
        summary = summarize(transcript)
        time.sleep(1)
        action_items = extract_action_items(transcript)
        time.sleep(1)
        key_decisions = extract_key_decisions(transcript)
        time.sleep(1)
        questions = extract_questions(transcript)

        hud_placeholder.markdown(render_hud(4), unsafe_allow_html=True)
        status_placeholder.info("⚡ Step 4/4: Vectorizing transcript into Chroma RAG database...")

        rag_chain = build_rag_chain(transcript)

        result = {
            "title": title,
            "transcript": transcript,
            "summary": summary,
            "action_items": action_items,
            "key_decisions": key_decisions,
            "open_questions": questions,
        }

        st.session_state["pipeline_result"] = result
        st.session_state["rag_chain"] = rag_chain
        st.session_state["chat_history"] = []

        hud_placeholder.empty()
        status_placeholder.empty()
        st.success("🎉 Video intelligence analysis & neural vector index ready!")
        st.rerun()

    except Exception as e:
        status_placeholder.error(f"❌ Error during processing: {str(e)}")

# Trigger Execution
if run_btn_1 and yt_url:
    lang = "hinglish" if "Hinglish" in lang_choice_1 else "english"
    execute_pipeline(yt_url.strip(), language=lang)

elif run_btn_2 and uploaded_file:
    os.makedirs("downloads", exist_ok=True)
    temp_path = os.path.join("downloads", uploaded_file.name)
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    lang = "hinglish" if "Hinglish" in lang_choice_2 else "english"
    execute_pipeline(temp_path, language=lang)

elif run_btn_3 and selected_cached:
    cache_path = os.path.join(downloads_dir, selected_cached)
    with open(cache_path, "r", encoding="utf-8") as f:
        cached_text = f.read()
    execute_pipeline("cached", language="english", direct_transcript=cached_text)

# Display Intelligence Dashboard If Ready
if st.session_state["pipeline_result"] is not None:
    res = st.session_state["pipeline_result"]

    # Top Video Title Banner & Export Toolbar
    render_title_banner(res["title"])
    render_export_bar(res)

    st.write("")

    # 4 Main Intelligence Tabs
    tab_summary, tab_actions, tab_decisions, tab_transcript = st.tabs([
        "📋 Executive Summary",
        "✅ Action Items",
        "🔑 Decisions & Questions",
        "📜 Full Transcript",
    ])

    with tab_summary:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(res["summary"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_actions:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        render_action_items(res["action_items"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_decisions:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        render_decisions_and_questions(res["key_decisions"], res["open_questions"])
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_transcript:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        words = len(res["transcript"].split())
        chars = len(res["transcript"])
        st.caption(f"📊 Length: **{words:,} words** | **{chars:,} characters**")
        st.markdown(f'<div class="transcript-box">{res["transcript"]}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Interactive RAG Chat Drawer
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">💬 Interactive Meeting Intelligence Chat</div>', unsafe_allow_html=True)
    st.caption("Ask questions about specific moments, speakers, numbers, or topics discussed in the video.")

    # Suggested Prompts
    st.markdown("**Suggested Questions:**")
    col_p1, col_p2, col_p3 = st.columns(3)
    preset_q = None
    with col_p1:
        if st.button("⚡ What are the fastest models mentioned?", key="q1"):
            preset_q = "What are the fastest models mentioned in the video?"
    with col_p2:
        if st.button("📋 Summarize key announcements", key="q2"):
            preset_q = "Summarize the major announcements and news items."
    with col_p3:
        if st.button("🚀 What are the next steps / tools?", key="q3"):
            preset_q = "What tools, models, or next steps should be tried?"

    # Chat Messages History
    for msg in st.session_state["chat_history"]:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-bubble-user">👤 <b>You:</b><br>{msg["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-bubble-ai">⚡ <b>AURA Assistant:</b><br>{msg["content"]}</div>', unsafe_allow_html=True)

    # User Input Field
    user_prompt = st.chat_input("Ask anything about this video transcript...") or preset_q

    if user_prompt:
        # Add user message
        st.session_state["chat_history"].append({"role": "user", "content": user_prompt})

        with st.spinner("Searching video context and synthesizing answer..."):
            rag_chain = st.session_state["rag_chain"]
            if rag_chain:
                answer = ask_question(rag_chain, user_prompt)
            else:
                answer = "RAG vector store is not initialized. Please re-analyze the video."

        # Add AI message
        st.session_state["chat_history"].append({"role": "assistant", "content": answer})
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
