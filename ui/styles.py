"""
Custom CSS Design System for Video RAG Intelligence Platform
Crafted for a sleek, bespoke dark obsidian & glassmorphism aesthetic.
"""

def get_custom_css() -> str:
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&family=Inter:wght@300;400;500;600;700&display=swap');

    /* Root Design Tokens */
    :root {
        --bg-main: #090B10;
        --bg-surface: #111522;
        --bg-surface-elevated: #181F33;
        --bg-glass: rgba(17, 21, 34, 0.75);
        --bg-glass-card: rgba(24, 31, 51, 0.6);
        --border-subtle: rgba(255, 255, 255, 0.08);
        --border-glow: rgba(99, 102, 241, 0.3);
        --text-primary: #F8FAFC;
        --text-secondary: #94A3B8;
        --text-muted: #64748B;
        --accent-indigo: #6366F1;
        --accent-cyan: #06B6D4;
        --accent-emerald: #10B981;
        --accent-amber: #F59E0B;
        --accent-rose: #F43F5E;
        --radius-sm: 8px;
        --radius-md: 14px;
        --radius-lg: 20px;
    }

    /* Global Overrides */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }

    .stApp {
        background: radial-gradient(circle at 50% 0%, #151A2E 0%, #090B10 60%, #06070A 100%);
        background-attachment: fixed;
    }

    /* Hide standard Streamlit header & footer */
    #MainMenu, header, footer {
        visibility: hidden !important;
        height: 0 !important;
    }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
        max-width: 1280px !important;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    ::-webkit-scrollbar-track {
        background: rgba(10, 13, 20, 0.5);
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(99, 102, 241, 0.3);
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(99, 102, 241, 0.6);
    }

    /* App Header Banner */
    .app-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1.25rem 2rem;
        background: var(--bg-glass);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
    }

    .brand-logo-wrap {
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .brand-icon {
        width: 44px;
        height: 44px;
        border-radius: var(--radius-md);
        background: linear-gradient(135deg, #6366F1 0%, #06B6D4 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
    }

    .brand-title {
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(135deg, #FFFFFF 0%, #CBD5E1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        line-height: 1.2;
    }

    .brand-subtitle {
        font-size: 0.8rem;
        color: var(--text-muted);
        font-weight: 500;
        margin: 0;
    }

    .header-badges {
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        padding: 0.35rem 0.85rem;
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.25);
        color: #34D399;
        font-size: 0.75rem;
        font-weight: 600;
        border-radius: 9999px;
        letter-spacing: 0.02em;
    }

    .status-dot {
        width: 7px;
        height: 7px;
        background-color: #10B981;
        border-radius: 50%;
        box-shadow: 0 0 8px #10B981;
        animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.4; transform: scale(0.85); }
    }

    /* Glass Cards */
    .glass-card {
        background: var(--bg-glass-card);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        padding: 1.75rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.25);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .glass-card:hover {
        border-color: rgba(99, 102, 241, 0.25);
    }

    .card-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }

    /* Input & Interactive Elements */
    .stTextInput > div > div > input {
        background: rgba(17, 21, 34, 0.8) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        color: #F8FAFC !important;
        font-size: 0.95rem !important;
        padding: 0.75rem 1rem !important;
        transition: all 0.2s ease !important;
    }

    .stTextInput > div > div > input:focus {
        border-color: var(--accent-indigo) !important;
        box-shadow: 0 0 16px rgba(99, 102, 241, 0.25) !important;
    }

    .stSelectbox > div > div {
        background: rgba(17, 21, 34, 0.8) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        color: #F8FAFC !important;
    }

    /* Modern Gradient Primary Button */
    .stButton > button {
        background: linear-gradient(135deg, #6366F1 0%, #4F46E5 100%) !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        padding: 0.75rem 1.75rem !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: var(--radius-md) !important;
        box-shadow: 0 4px 18px rgba(99, 102, 241, 0.35) !important;
        transition: all 0.2s ease !important;
        width: 100% !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 24px rgba(99, 102, 241, 0.5) !important;
        border-color: rgba(255, 255, 255, 0.3) !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
        background: rgba(17, 21, 34, 0.6);
        padding: 0.4rem;
        border-radius: var(--radius-md);
        border: 1px solid var(--border-subtle);
    }

    .stTabs [data-baseweb="tab"] {
        padding: 0.65rem 1.4rem;
        color: var(--text-secondary);
        font-weight: 600;
        font-size: 0.9rem;
        border-radius: var(--radius-sm);
        border: none !important;
        transition: all 0.2s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.25) 0%, rgba(6, 182, 212, 0.15) 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(99, 102, 241, 0.4) !important;
        box-shadow: 0 2px 10px rgba(99, 102, 241, 0.2);
    }

    /* Action Item Pill Cards */
    .action-item-card {
        background: rgba(24, 31, 51, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-left: 4px solid var(--accent-indigo);
        border-radius: var(--radius-sm);
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        transition: all 0.2s ease;
    }

    .action-item-card:hover {
        background: rgba(24, 31, 51, 0.8);
        border-color: rgba(99, 102, 241, 0.3);
        transform: translateX(4px);
    }

    /* Key Decisions & Open Questions Cards */
    .decision-card {
        background: rgba(16, 185, 129, 0.06);
        border: 1px solid rgba(16, 185, 129, 0.2);
        border-left: 4px solid var(--accent-emerald);
        border-radius: var(--radius-sm);
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
    }

    .question-card {
        background: rgba(245, 158, 11, 0.06);
        border: 1px solid rgba(245, 158, 11, 0.2);
        border-left: 4px solid var(--accent-amber);
        border-radius: var(--radius-sm);
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
    }

    /* Chat Assistant Layout */
    .chat-container {
        background: var(--bg-glass-card);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        padding: 1.5rem;
        margin-top: 1.5rem;
    }

    .chat-bubble-user {
        background: linear-gradient(135deg, #4F46E5 0%, #4338CA 100%);
        color: #FFFFFF;
        padding: 0.85rem 1.25rem;
        border-radius: 18px 18px 4px 18px;
        margin-bottom: 1rem;
        max-width: 80%;
        margin-left: auto;
        font-size: 0.95rem;
        box-shadow: 0 4px 14px rgba(79, 70, 229, 0.25);
    }

    .chat-bubble-ai {
        background: rgba(24, 31, 51, 0.85);
        border: 1px solid rgba(255, 255, 255, 0.08);
        color: #E2E8F0;
        padding: 1rem 1.35rem;
        border-radius: 18px 18px 18px 4px;
        margin-bottom: 1rem;
        max-width: 88%;
        font-size: 0.95rem;
        line-height: 1.6;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
    }

    .chat-source-tag {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.72rem;
        color: var(--accent-cyan);
        background: rgba(6, 182, 212, 0.1);
        border: 1px solid rgba(6, 182, 212, 0.25);
        padding: 0.15rem 0.5rem;
        border-radius: 4px;
        margin-top: 0.5rem;
    }

    /* Video Title Card */
    .video-title-card {
        padding: 1.25rem 1.5rem;
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(6, 182, 212, 0.08) 100%);
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: var(--radius-md);
        margin-bottom: 1.5rem;
    }

    .video-title-text {
        font-size: 1.25rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0;
    }

    /* Progress Stage HUD */
    .progress-hud {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.75rem;
        margin: 1.5rem 0;
    }

    .hud-step {
        padding: 0.85rem 1rem;
        background: rgba(17, 21, 34, 0.6);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-md);
        text-align: center;
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--text-muted);
        transition: all 0.3s ease;
    }

    .hud-step.active {
        background: rgba(99, 102, 241, 0.15);
        border-color: var(--accent-indigo);
        color: #818CF8;
        box-shadow: 0 0 14px rgba(99, 102, 241, 0.2);
    }

    .hud-step.completed {
        background: rgba(16, 185, 129, 0.1);
        border-color: rgba(16, 185, 129, 0.3);
        color: #34D399;
    }

    /* Prompt Suggestion Chips */
    .prompt-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.4rem 0.85rem;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 9999px;
        color: var(--text-secondary);
        font-size: 0.8rem;
        cursor: pointer;
        transition: all 0.2s ease;
        margin: 0.25rem 0.25rem 0.5rem 0;
    }

    .prompt-chip:hover {
        background: rgba(99, 102, 241, 0.15);
        border-color: rgba(99, 102, 241, 0.35);
        color: #FFFFFF;
    }

    /* Transcript Box */
    .transcript-box {
        background: rgba(10, 13, 20, 0.85);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-md);
        padding: 1.25rem;
        font-size: 0.92rem;
        line-height: 1.7;
        color: #CBD5E1;
        max-height: 480px;
        overflow-y: auto;
        white-space: pre-wrap;
    }
    </style>
    """
