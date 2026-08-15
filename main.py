import time
import os
from dotenv import load_dotenv
from utils.audio_processor import process_start
from core.transcriber import transcribe_all
from core.summarize import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.rag_engine import build_rag_chain, ask_question

load_dotenv()

def run_pipeline(source: str, language: str = "english") -> dict:
    print("\n🚀 Starting AI Video Assistant Pipeline...")
    chunks = process_start(source)
    transcript = transcribe_all(chunks, language)
    print("Raw transcription preview:\n", transcript[:300] + "..." if len(transcript) > 300 else transcript)

    # Cache transcript to disk so it's never lost
    os.makedirs("downloads", exist_ok=True)
    with open("downloads/last_transcript.txt", "w", encoding="utf-8") as f:
        f.write(transcript)

    print("\n✍️ Generating Title...")
    title = generate_title(transcript)
    time.sleep(1)

    print("📋 Generating Summary...")
    summary = summarize(transcript)
    time.sleep(1)

    print("✅ Extracting Action Items...")
    action_items = extract_action_items(transcript)
    time.sleep(1)

    print("🔑 Extracting Key Decisions...")
    key_decision = extract_key_decisions(transcript)
    time.sleep(1)

    print("❓ Extracting Open Questions...")
    questions = extract_questions(transcript)

    print("\n🧠 Building Vector Store & RAG Chain...")
    rag_chain = build_rag_chain(transcript)

    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_items,
        "key_decisions": key_decision,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }

if __name__ == "__main__":
    # CLI entry point
    source = input("Enter YouTube URL or local file path: ").strip()
    language = input("Language (english/hinglish): ").strip() or "english"
    result = run_pipeline(source, language)

    print("\n" + "=" * 60)
    print(f"📌 Title: {result['title']}")
    print(f"\n📋 Summary:\n{result['summary']}")
    print(f"\n✅ Action Items:\n{result['action_items']}")
    print(f"\n🔑 Key Decisions:\n{result['key_decisions']}")
    print(f"\n❓ Open Questions:\n{result['open_questions']}")
    print("=" * 60)

    # Phase 2 — Chat with your meeting via RAG
    print("\n💬 Chat with your meeting (type 'exit' to quit)\n")
    rag_chain = result["rag_chain"]
    while True:
        question = input("You: ").strip()
        if question.lower() in ["exit", "quit", "q"]:
            print("👋 Goodbye!")
            break
        if not question:
            continue
        answer = ask_question(rag_chain, question)
        print(f"\n🤖 Assistant: {answer}\n")

    
    

