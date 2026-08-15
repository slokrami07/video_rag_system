# ⚡ AURA // Multimodal Video RAG & Meeting Intelligence

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Mistral AI](https://img.shields.io/badge/Mistral_AI-LLM_%2B_Embeddings-FF7000?style=for-the-badge&logo=mistral&logoColor=white)
![Whisper](https://img.shields.io/badge/OpenAI-Whisper_STT-412991?style=for-the-badge&logo=openai&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF6F61?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-UI_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

**Transform any YouTube video, recorded meeting, or audio file into structured executive intelligence and an interactive RAG conversational assistant.**

[Features](#-key-features) • [Architecture](#-architecture) • [Quick Start](#-quick-start) • [UI Preview](#-user-interface) • [Environment Setup](#-environment-variables)

</div>

---

## 🌟 Overview

**AURA** is an end-to-end Multimodal Video Retrieval-Augmented Generation (RAG) system. It automatically acquires video/audio streams, transcribes speech with local **Whisper** or **Sarvam AI**, extracts actionable executive intelligence with **Mistral AI**, and vectorizes transcripts into **ChromaDB** for instant context-grounded conversational search.

---

## ✨ Key Features

- 📹 **Multi-Source Ingestion**: Ingest YouTube URLs or upload local video/audio files (`.mp4`, `.mkv`, `.mp3`, `.wav`, `.m4a`).
- 🎙️ **Dual-Engine Speech-to-Text**:
  - **Whisper (Local CPU/GPU)**: Fast, offline transcription for English content.
  - **Sarvam AI**: Speech-to-Text translation optimized for Hinglish & Indic audio.
- 📋 **Executive Intelligence Extraction**:
  - **Auto-Title Generation**: Concise, professional meeting titles.
  - **Structured Executive Summaries**: Key takeaways and bulleted synthesis.
  - **Action Items & Assignees**: Actionable task lists with owner and deadline detection.
  - **Decisions & Open Questions**: Side-by-side breakdown of key conclusions vs unresolved topics.
- 💬 **Grounded RAG Assistant**:
  - Powered by **Mistral AI (`mistral-small-latest` & `mistral-embed`)** + **ChromaDB**.
  - Query specific timestamps, quotes, numbers, or facts with strict hallucination guards.
- 🎨 **Bespoke Glassmorphic Dashboard**:
  - Obsidian-themed dark mode with live 4-stage pipeline telemetry HUD.
  - Multi-session caching (load previous transcripts in `<0.5s`).
- 📥 **One-Click Export**: Export structured intelligence as Markdown (`.md`) or raw text (`.txt`).

---

## 🏗️ Architecture

```mermaid
flowchart LR
    A[YouTube URL / Local Video] --> B[Audio Processing & Chunking\n<i>yt-dlp + pydub + FFmpeg</i>]
    B --> C[Speech-to-Text\n<i>Whisper / Sarvam AI</i>]
    C --> D[Executive Intelligence\n<i>Mistral AI LCEL</i>]
    C --> E[Vector Store Indexing\n<i>ChromaDB + Mistral Embeddings</i>]
    D --> F[Executive Dashboard\n<i>Streamlit Obsidian UI</i>]
    E --> G[Interactive RAG Chat\n<i>Context-Grounded Q&A</i>]
```

---

## 📁 Repository Structure

```text
video_rag_system/
├── app.py                     # Streamlit Obsidian Dashboard & RAG Chat
├── main.py                    # CLI Pipeline & Terminal RAG interface
├── requirements.txt           # Python dependencies
├── .env.example               # Example environment keys
├── core/
│   ├── transcriber.py         # Whisper & Sarvam AI transcription engine
│   ├── summarize.py           # Single-call & Map-Reduce summarization
│   ├── extractor.py           # Action items, decisions & questions extraction
│   ├── vector_store.py        # ChromaDB vector store & Mistral embeddings
│   └── rag_engine.py          # LangChain LCEL RAG chain & QA prompt logic
├── ui/
│   ├── styles.py              # Custom CSS design system (Obsidian / Glassmorphic)
│   └── components.py          # Header, HUD, Action Cards & Export toolbar
└── utils/
    └── audio_processor.py     # yt-dlp downloader, FFmpeg auto-detector & chunker
```

---

## 🚀 Quick Start

### 1. Prerequisites
- **Python 3.10+**
- **FFmpeg** installed and added to PATH:
  ```powershell
  # Windows (via winget)
  winget install Gyan.FFmpeg

  # macOS (via Homebrew)
  brew install ffmpeg

  # Linux (Ubuntu/Debian)
  sudo apt install ffmpeg
  ```

### 2. Clone & Install

```bash
git clone https://github.com/slokrami07/video_rag_system.git
cd video_rag_system
```

Install dependencies using [`uv`](https://github.com/astral-sh/uv) (recommended) or standard `pip`:

```bash
# Using uv (fastest)
uv venv
uv pip install -r requirements.txt

# Or using pip
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Keys

Create a `.env` file in the root directory:

```env
MISTRAL_API_KEY=your_mistral_api_key_here
SARVAM_API_KEY=your_sarvam_api_key_here     # Optional: only for Hinglish audio
WHISPER_MODEL=small                         # Options: tiny, base, small, medium
```

---

## 💻 Running the Application

### Option A: Web Dashboard (Recommended)

Launch the interactive dashboard:

```powershell
uv run streamlit run app.py
```
*Opens automatically in your browser at `http://localhost:8501`.*

### Option B: Terminal CLI Interface

Run the pipeline directly from your command line:

```powershell
uv run python main.py
```

---

## ⚙️ Environment Variables

| Variable | Required | Description | Default |
| :--- | :---: | :--- | :---: |
| `MISTRAL_API_KEY` | **Yes** | API Key from [Mistral AI Console](https://console.mistral.ai/) | — |
| `SARVAM_API_KEY` | No | API Key from [Sarvam AI](https://www.sarvam.ai/) (for Hinglish STT) | — |
| `WHISPER_MODEL` | No | Model size for local Whisper transcription | `small` |

---

## 🛠️ Built With

- **Orchestration**: [LangChain (LCEL)](https://python.langchain.com/)
- **LLM & Embeddings**: [Mistral AI (`mistral-small-latest`, `mistral-embed`)](https://mistral.ai/)
- **Vector Database**: [ChromaDB](https://www.trychroma.com/)
- **Speech Processing**: [OpenAI Whisper](https://github.com/openai/whisper) & [Sarvam AI](https://www.sarvam.ai/)
- **Media Ingestion**: [yt-dlp](https://github.com/yt-dlp/yt-dlp) & [PyDub](https://github.com/jiaaro/pydub)
- **Frontend / UI**: [Streamlit](https://streamlit.io/) with custom Obsidian Design System

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

<div align="center">
Built with ⚡ by <b>Slok Rami</b>
</div>
