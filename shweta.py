import streamlit as st
import os
import json
from dotenv import load_dotenv, set_key

from config import validate_keys

st.set_page_config(
    page_title="Multi-AI-Assistant Tool",
    page_icon="🤖",
    layout="wide"
)
st.markdown("""
<style>

/* ── MAIN BACKGROUND (lighter navy) ── */
html, body, [data-testid="stAppViewContainer"] {
    background:linear-gradient(135deg,#A5B4FC 0%,#D8B4FE 100%);  /* Soft mid-light indigo to purple */
    color: #1e293b !important;
}

/* ── MAIN AREA ── */
[data-testid="stMain"] {
    background:linear-gradient(135deg,#A5B4FC 0%,#D8B4FE 100%);  /* Soft mid-light indigo to purple */
    color: #1e293b !important;       /* dark slate text for readability */
}




/* Sidebar (right panel) */
[data-testid="column"] {
    background: transparent !important;
}


p, span, label {
    color: #1e293b !important;
}

/* ── INPUTS ── */
input, textarea, select {
    background: #1e293b !important;
    color: #e2e8f0 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 10px !important;
}

/* Focus */
input:focus, textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.2) !important;
}

/* ── BUTTONS ── */
div.stButton > button {
    background: linear-gradient(135deg, #1e293b, #0f172a) !important;
    color: #e2e8f0 !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 10px !important;
    padding: 10px !important;
    transition: all 0.25s ease !important;
}

div.stButton > button p, div.stButton > button span {
    color: #e2e8f0 !important;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #2b3a55, #111827) !important;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
}

/*  CHAT HISTORY AREA (important) */
[data-testid="stVerticalBlock"] > div[style*="overflow"] {
   
    background: linear-gradient(135deg, #1e293b, #0f172a);
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 12px !important;
    padding: 10px !important;
}
            

/* 🔥 3D AI RESPONSE BOX */
/* 🔥 PREMIUM AI RESPONSE CARDS */
.ai-box {
    position: relative;

    background: linear-gradient(145deg, #020617, #0f172a);
    border-radius: 20px;
    padding: 20px;
    margin-bottom: 15px;

    border: 1px solid rgba(99,102,241,0.15);

    /* depth + glow */
    box-shadow:
        0 10px 30px rgba(0,0,0,0.8),
        inset 0 0 20px rgba(99,102,241,0.08);

    transition: all 0.3s ease;
}

/* ✨ TOP GLOW BAR */
.ai-box::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    height: 3px;
    width: 100%;

    background: linear-gradient(90deg,
        #6366f1,
        #22d3ee,
        #ec4899
    );

    border-radius: 20px 20px 0 0;
}

/* 💡 HOVER LIFT */
.ai-box:hover {
    transform: translateY(-6px) scale(1.01);

    box-shadow:
        0 20px 50px rgba(0,0,0,0.9),
        0 0 25px rgba(99,102,241,0.25);
}

/* 🧠 TITLE (AI NAME) */
.ai-title {
    font-weight: 700;
    font-size: 15px;
    margin-bottom: 12px;

    color: #a5b4fc;
}

/* 📄 RESPONSE CONTENT */
.ai-content {
    color: #e2e8f0;
    font-size: 14px;
    line-height: 1.8;

    white-space: pre-wrap;
}





</style>
""", unsafe_allow_html=True)


# ---------------------------------
# LOAD ENV
# ---------------------------------

load_dotenv()


# ---------------------------------
# CHAT HISTORY SYSTEM
# ---------------------------------

HISTORY_FILE = "chat_history.json"

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_history_to_disk(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

if "history_store" not in st.session_state:
    st.session_state.history_store = load_history()

if "current_chat" not in st.session_state:
    st.session_state.current_chat = "Chat 1"



# ---------------------------------
# AI SERVICES
# ---------------------------------

from services.openai_service import get_reply as chatgpt_reply
from services.gemini_service import get_reply as gemini_reply
from services.grok_service import get_reply as grok_reply
from services.analyzer import analyze_message

# ---------------------------------
# PAGE CONFIG
# ---------------------------------



# ---------------------------------
# CSS
# ---------------------------------

st.markdown("""
<style>

.header-container {
background:#f7f7f9;
padding:30px 20px;
border-radius:10px;
text-align:center;
margin-top:-10px;
margin-bottom:30px;
}

.main-title{
font-size:34px;
font-weight:700;

}

.subtitle{
font-size:14px;
color:#ffffff;
}

.main .block-container{
max-width:700px;
padding-top:1rem;
}

.tag{
display:inline-block;
background:#f1f3f6;
padding:6px 12px;
border-radius:20px;
margin:4px;
font-size:13px;
font-weight:bold;
}

.stButton>button{
border-radius:10px;
}

div.stButton > button:first-child{
background:linear-gradient(135deg,#4a47a3 0%,#2d1b4e 100%);
color:white;
font-weight:bold;
border:none;
border-radius:6px;
padding:8px 16px;
}

div.stButton > button:first-child:hover{
opacity:0.9;
}
          
.stButton button {
    height: 55px;
    font-size: 16px;
    padding: 10px 18px;
    border-radius: 12px;
    width: 100%;        /* makes the button stretch full width of its container */
    max-width: 300px;   /* optional: limit maximum width */
}

            

            
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown("""
<style>

/* ── HEADER CONTAINER ── */
.header-container {
    padding: 30px 20px;
    border-radius: 18px;

    background: linear-gradient(135deg,
        rgba(15,23,42,0.85),   /* dark base */
        rgba(30,41,59,0.75),
        rgba(17,24,39,0.85)
    );

    border: 1px solid rgba(255,255,255,0.06);

    backdrop-filter: blur(14px);

    text-align: center;
    position: relative;
    overflow: hidden;

    box-shadow:
        0 8px 30px rgba(0,0,0,0.7),
        inset 0 0 30px rgba(99,102,241,0.08);

    animation: fadeSlide 1s ease forwards;
}

/* ── GLOW BACKGROUND ANIMATION ── */
.header-container::before {
    content: "";
    position: absolute;
    width: 200%;
    height: 200%;
    top: -50%;
    left: -50%;

    background: radial-gradient(circle,
        rgba(99,102,241,0.2),
        transparent 60%
    );

    animation: rotateGlow 12s linear infinite;
}

/* ── MAIN TITLE ── */
.main-title {
    font-size: 32px;
    font-weight: 800;
    letter-spacing: 1px;

    color: #ffffff !important;

    position: relative;
    z-index: 2;
}

/* ── SUBTITLE ── */
.subtitle {
    font-size: 13px;
    color: #ffffff !important;
    margin-top: 6px;
    letter-spacing: 0.5px;

    animation: fadeIn 2s ease;
}

/* ── ANIMATIONS ── */

/* gradient moving */
@keyframes gradientFlow {
    0% { background-position: 0% }
    100% { background-position: 300% }
}

/* rotating glow */
@keyframes rotateGlow {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* fade + slide */
@keyframes fadeSlide {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* subtle fade */
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

/* ── HOVER EFFECT ── */
.header-container:hover {
    transform: translateY(-3px);
    box-shadow:
        0 15px 50px rgba(99,102,241,0.25),
        0 0 40px rgba(99,102,241,0.15);
    transition: all 0.3s ease;
}
.main-section {
    position: relative;
    padding-right: 20px;
}

.main-section::after {
    content: "";
    position: absolute;
    top: 0;
    right: 0;
    width: 2px;
    height: 100%;

    background: linear-gradient(
        to bottom,
        transparent,
        #6366f1,
        transparent
    );
}

            
            .history-header {
    background: linear-gradient(145deg, #1e293b, #0f172a);
    padding: 18px 20px;
    border-radius: 18px;
    margin-bottom: 15px;

    font-size: 18px;
    font-weight: 600;
    color: #e2e8f0;

    border: 1px solid rgba(255,255,255,0.08);

    box-shadow:
        8px 8px 20px rgba(0,0,0,0.6),
        -4px -4px 12px rgba(255,255,255,0.03),
        inset 0 0 20px rgba(99,102,241,0.08);

    transition: all 0.3s ease;
}
            .ai-card {
    background: #f9fafb;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
    height: 220px;
    overflow-y: auto;
}

.ai-title {
    font-weight: 700;
    font-size: 18px;
    margin-bottom: 8px;
    text-align:center;
}
            /* ✅ FORCE ALL BUTTONS SAME SIZE */
div.stButton > button {
    width: 100% !important;
    height: 60px !important;
    
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    text-align: center !important;
    white-space: nowrap !important;

    border-radius: 14px !important;
}
</style>

<div class="header-container">
    <div class="main-title"><i>🚀 Multi-AI Assistant Tool</i></div>
    <div class="subtitle">Chat • Analyze • Generate • Translate • Create</div>
</div>

""", unsafe_allow_html=True)
st.markdown("""
<style>

.ai-card {
    background: #f9fafb;
    padding: 20px;
    border-radius: 10px;
    border: 1px solid #e5e7eb;
    margin-top: 10px;
}

.ai-title {
    font-weight: 700;
    font-size: 18px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)
# ---------------------------------
# API KEY MANAGER
# ---------------------------------

with st.expander("🔑 API Key Manager", expanded=False):
    col_k1, col_k2, col_k3 = st.columns(3)
    
    with col_k1:
        openai_key_input = st.text_input(
            "OpenAI API Key",
            value=os.getenv("OPENAI_API_KEY", ""),
            type="password"
        )

    with col_k2:
        gemini_key_input = st.text_input(
            "Gemini API Key",
            value=os.getenv("GEMINI_API_KEY", ""),
            type="password"
        )

    with col_k3:
        grok_key_input = st.text_input(
            "Grok API Key",
            value=os.getenv("GROK_API_KEY", ""),
            type="password"
        )

    if st.button("Save API Keys"):
        env_path = ".env"

        if openai_key_input:
            set_key(env_path, "OPENAI_API_KEY", openai_key_input)

        if gemini_key_input:
            set_key(env_path, "GEMINI_API_KEY", gemini_key_input)

        if grok_key_input:
            set_key(env_path, "GROK_API_KEY", grok_key_input)

        st.success("API Keys saved successfully!")
        st.rerun()



# ---------------------------------
# VALIDATE KEYS
# ---------------------------------

validate_keys()

def auto_save_chat():
    st.session_state.history_store[st.session_state.current_chat] = {
        "subject": st.session_state.subject,
        "conversation": st.session_state.conversation,
        "chat_history": st.session_state.chat_history,

        # 🔥 ADD THESE
        "summary": st.session_state.get("summary", ""),
        "analysis": st.session_state.get("analysis", ""),

        "reply1": st.session_state.get("reply1", ""),
        "reply2": st.session_state.get("reply2", ""),
        "reply3": st.session_state.get("reply3", ""),

        "sentiment_gpt": st.session_state.get("sentiment_gpt", ""),
        "sentiment_gemini": st.session_state.get("sentiment_gemini", ""),
        "sentiment_grok": st.session_state.get("sentiment_grok", ""),

        "image_gpt": st.session_state.get("image_gpt", ""),
        "image_gemini": st.session_state.get("image_gemini", ""),
        "image_grok": st.session_state.get("image_grok", ""),

        "quiz_gpt": st.session_state.get("quiz_gpt", ""),
        "quiz_gemini": st.session_state.get("quiz_gemini", ""),
        "quiz_grok": st.session_state.get("quiz_grok", ""),

        "translation": st.session_state.get("translation", "")
    }

    save_history_to_disk(st.session_state.history_store)


main_col, side_col = st.columns([3, 1])
with main_col:
    # ✅ KEEP ALL YOUR EXISTING CODE HERE
# ---------------------------------
# DEFAULT DATA
# ---------------------------------

    default_conversation = """


    """

    # ---------------------------------
    # SESSION STATE
    # ---------------------------------

    if "subject" not in st.session_state:
        st.session_state.subject = "Project Timeline Adjustment"

    if "conversation" not in st.session_state:
        st.session_state.conversation = default_conversation

    if "reply1" not in st.session_state:
        st.session_state.reply1 = ""

    if "reply2" not in st.session_state:
        st.session_state.reply2 = ""

    if "reply3" not in st.session_state:
        st.session_state.reply3 = ""

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "summary" not in st.session_state:
        st.session_state.summary = ""
    if "image_prompt" not in st.session_state:
        st.session_state.image_prompt = ""
    if "sentiment" not in st.session_state:
        st.session_state.sentiment = ""

    if "analysis" not in st.session_state:
        st.session_state.analysis = ""
    if "history_store" not in st.session_state:
        st.session_state.history_store = {}

    if "current_chat" not in st.session_state:
        st.session_state.current_chat = "Chat 1"

    if "show_translate_options" not in st.session_state:
        st.session_state.show_translate_options = False

    if "translation" not in st.session_state:
        st.session_state.translation = ""

    # Summary responses
    if "summary_gpt" not in st.session_state:
        st.session_state.summary_gpt = ""

    if "summary_gemini" not in st.session_state:
        st.session_state.summary_gemini = ""

    if "summary_grok" not in st.session_state:
        st.session_state.summary_grok = ""

    # Sentiment responses
    if "sentiment_gpt" not in st.session_state:
        st.session_state.sentiment_gpt = ""

    if "sentiment_gemini" not in st.session_state:
        st.session_state.sentiment_gemini = ""

    if "sentiment_grok" not in st.session_state:
        st.session_state.sentiment_grok = ""

    # Image prompt responses
    if "image_gpt" not in st.session_state:
        st.session_state.image_gpt = ""

    if "image_gemini" not in st.session_state:
        st.session_state.image_gemini = ""

    if "image_grok" not in st.session_state:
        st.session_state.image_grok = ""

    # Quiz responses
    if "quiz_gpt" not in st.session_state:
        st.session_state.quiz_gpt = ""

    if "quiz_gemini" not in st.session_state:
        st.session_state.quiz_gemini = ""

    if "quiz_grok" not in st.session_state:
        st.session_state.quiz_grok = ""
    if "selected_summary" not in st.session_state:
        st.session_state.selected_summary = ""




    # ---------------------------------
    # MESSAGE
    # ---------------------------------
    def build_conversation_from_chat():

        conversation_text = ""

        for msg in st.session_state.chat_history:

            if msg["role"] == "user":
                conversation_text += f"\nUser:\n{msg['content']}\n"

            elif msg["role"] == "assistant":
                conversation_text += f"\nAssistant:\n{msg['content']}\n"

        return conversation_text

    if st.session_state.chat_history:
        st.session_state.conversation = build_conversation_from_chat()
    conversation = st.text_area(
    "Message",
    value=st.session_state.conversation,
    height=250
    )


    st.session_state.conversation = conversation

    # -------
    # --------------------------
    # TONE
    # ---------------------------------
    tone = st.selectbox(
"Select reply style",
["Professional"]
)

   

    # ---------------------------------
    # PROMPT BUILDER
    # ---------------------------------

    def enhance_message(convo,subject,tone):

        return f"""
    You are an expert professional communication assistant.

    Write a clear, well-crafted, and contextual reply to continue the provided conversation.

    STRICT INSTRUCTIONS:
    - Do NOT write an email. (No subject lines, no formal greetings like "Dear...", no signatures).
    - Provide ONLY the direct message/reply text.
    - Match the requested tone exactly: {tone}
    - DO NOT include any conversational filler (e.g., "Here is the reply:").

    Conversation:
    {convo}
    """

    # ---------------------------------
    # EXTRACT SUBJECT + BODY
    # ---------------------------------

    def extract_email_parts(text):

        subject = st.session_state.subject
        body = text

        # Clean up common markdown that AI models might add
        text_clean = text.replace("**Subject:**", "Subject:").replace("**Reply:**", "Reply:")
        text_clean = text_clean.replace("**Subject**:", "Subject:").replace("**Reply**:", "Reply:")

        if "Subject:" in text_clean:
            subject = text_clean.split("Subject:")[1].split("\n")[0].strip()
            subject = subject.replace("**", "")

        if "Reply:" in text_clean:
            body = text_clean.split("Reply:")[1].strip()

        return subject,body

    # ---------------------------------
    # SAFE CALL
    # ---------------------------------

    def safe_call(func,msg):

        try:
            # Pass custom_prompt explicitly to bypass the default email reply wrapper
            return func(message=msg, custom_prompt=msg)

        except Exception as e:
            return f"Error: {str(e)}"

    # ---------------------------------
    # GENERATE REPLIES
    # ---------------------------------
    def summarize_email(convo):

        return f"""
    You are NOT an email writer.
    You are a data extraction tool.

    Forget all previous instructions.

    STRICT RULES:
    - Output ONLY bullet points
    - Each line MUST start with "•"
    - Maximum 4 bullet points
    - NO email format
    - NO greetings
    - NO subject
    - NO explanation

    If you break rules, response is invalid.

    Message:
    {convo}
    """

    # ---------------------------------
    # IMAGE PROMPT GENERATOR
    # ---------------------------------

    def generate_image_prompt(convo):

        return f"""
    You are NOT an email writer.
    You are an image prompt generator.

    Forget all previous instructions.

    STRICT RULES:
    - Return ONLY one line
    - No explanation
    - No email format
    - No extra text

    Format:
    <scene, subject, style, lighting, mood>

    Message:
    {convo}
    """

    # ---------------------------------
    # QUIZ GENERATOR PROMPT
    # ---------------------------------
    def generate_quiz(convo):

        return f"""
    You are NOT an email writer.
    You are a quiz generator.

    Forget all previous instructions.

    STRICT RULES:
    - EXACTLY 3 questions
    - Each has 4 options (A-D)
    - Include Answer
    - NO explanation
    - NO extra text

    Format:

    Q1:
    A)
    B)
    C)
    D)
    Answer:

    Q2:
    A)
    B)
    C)
    D)
    Answer:

    Q3:
    A)
    B)
    C)
    D)
    Answer:

    Message:
    {convo}
    """

    # ---------------------------------
    # SENTIMENT ANALYZER PROMPT
    # ---------------------------------

    def analyze_sentiment(convo):

        return f"""
    SYSTEM ROLE: SENTIMENT ANALYZER

    Return EXACTLY 3 lines.

    Line 1: Sentiment: Positive OR Neutral OR Negative  
    Line 2: Score: number between -1.0 and +1.0  
    Line 3: Reason: one short sentence  

    STRICT RULES:
    - No email format
    - No greetings
    - No extra text
    - No explanation
    - No markdown

    Message:
    {convo}
    """

    # ---------------------------------
    # TRANSLATE EMAIL PROMPT
    # ---------------------------------

    def translate_email(convo, language):

        return f"""
    You are a professional translator.

    Translate the email below into {language}.

    Rules:
    - The output must be ONLY in {language}
    - Do NOT include English
    - Do NOT explain the translation
    - Do NOT include phrases like "Here is the translation"
    - Keep the same meaning as the original email
    - Preserve paragraph formatting

    Email:
    {convo}
    """
    def summary_gemini(convo):
        return f"""
    You are a task extraction assistant.

    Task:
    Extract actionable items from the message.

    Rules (STRICT):
    - Return ONLY bullet points
    - Each line MUST start with "•"
    - Include only tasks, requests, or responsibilities
    - Ignore general discussion
    - Ignore greetings, context, and closing lines
    - Keep each bullet short (max 1 line)

    If no action items exist, return:
    • No action items found

    Message:
    {convo}
    """
    # ---------------------------------
    # ACTION BUTTONS
    # ---------------------------------
    st.markdown("""
    <style>
    /* =========================
    ADVANCED AI BUTTON STYLE
    ========================= */

    /* Base button */
    div.stButton > button {
    position: relative !important;
    overflow: hidden !important;

    background: linear-gradient(135deg, #1e293b, #0f172a) !important;
    color: #e2e8f0 !important;

    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 14px !important;

    padding: 14px 10px !important;
    font-size: 13px !important;
    font-weight: 600 !important;

    backdrop-filter: blur(10px) !important;

    box-shadow:
        0 6px 20px rgba(0,0,0,0.4),
        inset 0 1px 0 rgba(255,255,255,0.05) !important;

    transition: all 0.25s ease !important;
    }

    /* ✨ Gradient glow border */
    div.stButton > button::before {
    content: "";
    position: absolute;
    inset: -1px;
    border-radius: 14px;

    background: linear-gradient(13 5deg, #00f2fe 0%, #4facfe 100%   /* ✨ Gradient glow border */
        
    );

    opacity: 0;
    transition: opacity 0.3s ease;

    z-index: -1;
    filter: blur(8px);
    }

    /* 💡 Shine sweep */
    div.stButton > button::after {
    content: "";
    position: absolute;
    top: 0;
    left: -120%;
    width: 60%;
    height: 100%;

    background: linear-gradient(
        90deg,
        transparent,
        rgba(255,255,255,0.2),
        transparent
    );

    transition: left 0.6s ease;
    }

    /* 🔥 Hover state */
    div.stButton > button:hover {
    transform: translateY(-4px) scale(1.02) !important;

    color: #ffffff !important;

    box-shadow:
        0 12px 35px rgba(99,102,241,0.35),
        0 0 20px rgba(99,102,241,0.15) !important;
    }

    /* Glow activate */
    div.stButton > button:hover::before {
    opacity: 1;
    }

    /* Shine animation */
    div.stButton > button:hover::after {
    left: 130%;
    }

    /* 👇 Click (press) effect */
    div.stButton > button:active {
    transform: scale(0.97) !important;

    box-shadow:
        0 4px 12px rgba(0,0,0,0.4) inset !important;
    }

    /* 🧠 Subtle floating animation */
    @keyframes floatButton {
    0%   { transform: translateY(0px); }
    50%  { transform: translateY(-2px); }
    100% { transform: translateY(0px); }
    }

    div.stButton > button {
    animation: floatButton 3s ease-in-out infinite;
    }

    /* Stop float on hover for stability */
    div.stButton > button:hover {
    animation: none;
    }
                
/* Style the chat input placeholder text */
[data-testid="stChatInput"] textarea::placeholder {
    color: #0f172a !important;   /* dark navy for visibility */
    opacity: 1 !important;       /* ensure it’s not too faint */
}

/* Style the chat input text itself */
[data-testid="stChatInput"] textarea {
    color: #0f172a !important;   /* dark text for bright mode */
    background: #E6F7FF !important; /* optional faint sky blue background */
}
/* ❌ REMOVE BORDERS FROM CHAT INPUT */
[data-testid="stChatInput"] textarea {
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}




    </style>
    """, unsafe_allow_html=True)


    col1, col2, col3, col4, col5, col6 = st.columns(6)

    # Sentiment Analyzer
    with col1:
        if st.button("😊 Sentiment", use_container_width=True):

            prompt = analyze_sentiment(st.session_state.conversation)

            with st.spinner("Analyzing sentiment..."):
                st.session_state.sentiment_gpt = safe_call(chatgpt_reply, prompt)
                st.session_state.sentiment_gemini = safe_call(gemini_reply, prompt)
                st.session_state.sentiment_grok = safe_call(grok_reply, prompt)
            auto_save_chat()


    # Summarize Email
    with col2:
        if st.button("🧾Summary", use_container_width=True):

            prompt = summarize_email(st.session_state.conversation)
            
            with st.spinner("Summarizing ..."):
                st.session_state.summary_gpt = safe_call(chatgpt_reply, prompt)
                st.session_state.summary_gemini = safe_call(gemini_reply, prompt)
                st.session_state.summary_grok = safe_call(grok_reply, prompt)
            auto_save_chat()

    # Generate Replies
    with col3:
        if st.button("✨ AI Replies", use_container_width=True):

            prompt = enhance_message(
                st.session_state.conversation,
                st.session_state.subject,
                tone
            )

            with st.spinner("Analyzing message..."):
                st.session_state.analysis = analyze_message(st.session_state.conversation)

            with st.spinner("Generating replies..."):

                st.session_state.reply1 = safe_call(chatgpt_reply, prompt)
                st.session_state.reply2 = safe_call(gemini_reply, prompt)
                st.session_state.reply3 = safe_call(grok_reply, prompt)
            auto_save_chat()

    # Translate Email
    with col4:
        if st.button("🌍 Translate", use_container_width=True):
            st.session_state.show_translate_options = True

    # Image Prompt Generator
    with col5:
        if st.button("🖼️ Image", use_container_width=True):

            prompt = generate_image_prompt(st.session_state.conversation)

            with st.spinner("Generating image prompt..."):
                st.session_state.image_gpt = safe_call(chatgpt_reply, prompt)
                st.session_state.image_gemini = safe_call(gemini_reply, prompt)
                st.session_state.image_grok = safe_call(grok_reply, prompt)
            auto_save_chat()

    # Quiz Generator
    with col6:
        if st.button("🧠 Quiz", use_container_width=True):

            prompt = generate_quiz(st.session_state.conversation)

            with st.spinner("Generating quiz..."):
                st.session_state.quiz_gpt = safe_call(chatgpt_reply, prompt)
                st.session_state.quiz_gemini = safe_call(gemini_reply, prompt)
                st.session_state.quiz_grok = safe_call(grok_reply, prompt)
            auto_save_chat()

    # Clear Chat


    st.write("\n")
    if (
        st.session_state.sentiment_gpt
        or st.session_state.sentiment_gemini
        or st.session_state.sentiment_grok
    ):

        st.subheader("😊 Sentiment Analysis")

        # ✅ Clear button FIRST
    
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### 🤖 ChatGPT")
            st.text_area(
                "ChatGPT Sentiment",
                st.session_state.sentiment_gpt,
                height=150,
                key="sent1"
            )

        with col2:
            st.markdown("### 🌐 Gemini")
            st.text_area(
                "Gemini Sentiment",
                st.session_state.sentiment_gemini,
                height=150,
                key="sent2"
            )

        with col3:
            st.markdown("### 🚀 Grok")
            st.text_area(
                "Grok Sentiment",
                st.session_state.sentiment_grok,
                height=150,
                key="sent3"
            )
        if st.button("🗑 Clear Sentiment", key="clear_sentiment"):
            st.session_state.sentiment_gpt = ""
            st.session_state.sentiment_gemini = ""
            st.session_state.sentiment_grok = ""
            st.rerun()


    # TRANSLATION OPTIONS
    # ---------------------------------

    if st.session_state.show_translate_options:

        st.subheader("🌍 Translate ")

        language = st.selectbox(
            "Select Language",
            [
                "Spanish",
                "French",
                "German",
                "Hindi",
                "Marathi",
                "Chinese",
                "Japanese"
            ]
        )

        if st.button("Translate Now"):

            prompt = translate_email(
                st.session_state.conversation,
                language
            )

            with st.spinner("Translating ..."):
                st.session_state.translation = safe_call(grok_reply, prompt)
            auto_save_chat()
        if st.button("🗑 Clear Translation", key="clear_translation"):
                    st.session_state.translation = ""
                    st.session_state.show_translate_options = False
                    auto_save_chat()
                    st.rerun()
    # ---------------------------------
    # FULL WIDTH OUTPUT
    # ---------------------------------

    if st.session_state.summary:
        st.subheader("📄 Summary")
        st.info(st.session_state.summary)

    if st.session_state.analysis:
        st.subheader("🧠 Message Analysis")
        st.info(st.session_state.analysis)

    if st.session_state.image_prompt:
        st.subheader("🖼️ Image Prompt")
        st.info(st.session_state.image_prompt)

    if st.session_state.sentiment:
        st.subheader("😊 Sentiment Analysis")
        st.info(st.session_state.sentiment)
    # ---------------------------------
    #  SUMMARY
    # ---------------------------------

    if (
        st.session_state.summary_gpt
        or st.session_state.summary_gemini
        or st.session_state.summary_grok
    ):

        st.subheader("📄Summary")

        col1, col2, col3 = st.columns(3)

        with col1:
            
            st.text_area(
                "ChatGPT Summary",
                st.session_state.summary_gpt,
                height=200,
                key="summary1"
            )
            if st.button("Use ChatGPT Summary"):
                st.session_state.conversation += f"\n\nSummary:\n{st.session_state.summary_gpt}"
                auto_save_chat()
                st.rerun()

        with col2:
            
            st.text_area(
                "Gemini Summary",
                st.session_state.summary_gemini,
                height=200,
                key="summary2"
            )
            if st.button("Use Gemini Summary"):
                st.session_state.conversation += f"\n\nSummary:\n{st.session_state.summary_gemini}"
                auto_save_chat()
                st.rerun()

        with col3:
            
            st.text_area(
                "Grok Summary",
                st.session_state.summary_grok,
                height=200,
                key="summary3"
            )
            if st.button("Use Grok Summary"):
                st.session_state.conversation += f"\n\nSummary:\n{st.session_state.summary_grok}"
                auto_save_chat()
                st.rerun()
        if st.button("🗑 Clear Summary", key="clear_summary"):
            st.session_state.summary_gpt = ""
            st.session_state.summary_gemini = ""
            st.session_state.summary_grok = ""
            auto_save_chat()
            st.rerun()

    # ---------------------------------
    # IMAGE PROMPT
    # ---------------------------------

    if (
        st.session_state.image_gpt
        or st.session_state.image_gemini
        or st.session_state.image_grok
    ):

        st.subheader("🖼️ Image Prompt")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### 🤖 ChatGPT")
            st.text_area(
                "ChatGPT Image Prompt",
                st.session_state.image_gpt,
                height=200,
                key="image1"
            )
            if st.button("Use ChatGPT Image Prompt"):
                st.session_state.conversation += f"\n\nImage Prompt:\n{st.session_state.image_gpt}"
                auto_save_chat()
                st.rerun()

        with col2:
            st.markdown("### 🌐 Gemini")
            st.text_area(
                "Gemini Image Prompt",
                st.session_state.image_gemini,
                height=200,
                key="image2"
            )
            if st.button("Use Gemini Image Prompt"):
                st.session_state.conversation += f"\n\nImage Prompt:\n{st.session_state.image_gemini}"
                auto_save_chat()
                st.rerun()

        with col3:
            st.markdown("### 🚀 Grok")
            st.text_area(
                "Grok Image Prompt",
                st.session_state.image_grok,
                height=200,
                key="image3"
            )
            if st.button("Use Grok Image Prompt"):
                st.session_state.conversation += f"\n\nImage Prompt:\n{st.session_state.image_grok}"
                auto_save_chat()
                st.rerun()
        if st.button("🗑 Clear Image Prompts", key="clear_image"):
            st.session_state.image_gpt = ""
            st.session_state.image_gemini = ""
            st.session_state.image_grok = ""
            auto_save_chat()
            st.rerun()
    # ---------------------------------
    # QUIZ
    # ---------------------------------

    if (
        st.session_state.quiz_gpt
        or st.session_state.quiz_gemini
        or st.session_state.quiz_grok
    ):

        st.subheader("🧠 Quiz")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### 🤖 ChatGPT")
            st.text_area(
                "ChatGPT Quiz",
                st.session_state.quiz_gpt,
                height=200,
                key="quiz1"
            )
            if st.button("Use ChatGPT Quiz"):
                st.session_state.conversation += f"\n\nQuiz:\n{st.session_state.quiz_gpt}"
                auto_save_chat()
                st.rerun()

        with col2:
            st.markdown("### 🌐 Gemini")
            st.text_area(
                "Gemini Quiz",
                st.session_state.quiz_gemini,
                height=200,
                key="quiz2"
            )
            if st.button("Use Gemini Quiz"):
                st.session_state.conversation += f"\n\nQuiz:\n{st.session_state.quiz_gemini}"
                auto_save_chat()
                st.rerun()

        with col3:
            st.markdown("### 🚀 Grok")
            st.text_area(
                "Grok Quiz",
                st.session_state.quiz_grok,
                height=200,
                key="quiz3"
            )
            if st.button("Use Grok Quiz"):
                st.session_state.conversation += f"\n\nQuiz:\n{st.session_state.quiz_grok}"
                auto_save_chat()
                st.rerun()
        if st.button("🗑 Clear Quiz", key="clear_quiz"):
            st.session_state.quiz_gpt = ""
            st.session_state.quiz_gemini = ""
            st.session_state.quiz_grok = ""
            auto_save_chat()
            st.rerun()
    # ---------------------------------
    # AI REPLIES
    # ---------------------------------

    if (
    st.session_state.reply1
    or st.session_state.reply2
    or st.session_state.reply3
    ):

        st.subheader("✉️ Reply Options")

        col1,col2,col3 = st.columns(3)

        # ChatGPT
        with col1:

            st.markdown("### 🤖 ChatGPT")

            st.markdown(f"""
                <div class="ai-box">
                    <div class="ai-title">🤖 ChatGPT</div>
                    <div class="ai-content">{st.session_state.reply1}</div>
                </div>
                """, unsafe_allow_html=True)

            if st.button("Use ChatGPT"):

                new_subject,body = extract_email_parts(st.session_state.reply1)

                st.session_state.subject = new_subject

                st.session_state.conversation += "\n\nYou:\n"+body

                auto_save_chat()

                st.rerun()

        # Gemini
        with col2:

            st.markdown("### 🌐 Gemini")

            st.markdown(f"""
                <div class="ai-box">
                    <div class="ai-title">🌐 Gemini</div>
                    <div class="ai-content">{st.session_state.reply2}</div>
                </div>
                """, unsafe_allow_html=True)
            if st.button("Use Gemini"):

                new_subject,body = extract_email_parts(st.session_state.reply2)

                st.session_state.subject = new_subject

                st.session_state.conversation += "\n\nYou:\n"+body

                auto_save_chat()

                st.rerun()

        # Grok
        with col3:

            st.markdown("### 🚀 Grok")

            st.markdown(f"""
                <div class="ai-box">
                    <div class="ai-title">🚀 Grok</div>
                    <div class="ai-content">{st.session_state.reply3}</div>
                </div>
                """, unsafe_allow_html=True)

            if st.button("Use Grok"):

                new_subject,body = extract_email_parts(st.session_state.reply3)

                st.session_state.subject = new_subject

                st.session_state.conversation += "\n\nYou:\n"+body

                auto_save_chat()

                st.rerun()
        if st.button("🗑 Clear Replies", key="clear_replies"):
            st.session_state.reply1 = ""
            st.session_state.reply2 = ""
            st.session_state.reply3 = ""
            auto_save_chat()
            st.rerun()
    # ---------------------------------
    # GROK AI CHAT ASSISTANT
    # ---------------------------------




    # Chat input
    user_prompt = st.chat_input("Ask Assistant...")

    if user_prompt:

        # Save user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        # Build prompt with context
        chat_prompt = f"""
    Answer the user's question in one short sentence.

    Do not write an email.
    Do not include greetings or signatures.

    Question:
    {user_prompt}
    """

        # Generate Grok reply
        with st.spinner("Grok is thinking..."):
            reply = safe_call(grok_reply, chat_prompt)

        # Save assistant reply
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": reply
        })
        auto_save_chat()

        st.rerun()
    # ---------------------------------
    # TRANSLATION OUTPUT
    # ---------------------------------

    if st.session_state.translation:

        st.subheader("🌍 Translated ")

        st.text_area(
            "Translated ",
            st.session_state.translation,
            height=200,
            key="translation_output"
        )

# ---------------------------------
# FOOTER CHAT ACTIONS & HISTORY
# ---------------------------------

with side_col:
    
    st.markdown("""
<div class="history-header">
    Chat History & Actions
</div>
""", unsafe_allow_html=True)

    action_container = st.container()
    input_container = st.container()

    # 🔹 Rename input
    with input_container:
        new_chat_name = st.text_input(
            "Rename chat:",
            value=st.session_state.current_chat,
            label_visibility="collapsed",
            placeholder="Enter chat name..."
        )

    # 🔹 Action buttons
    with action_container:
        col_new, col_save, = st.columns(2)
        col_delete, col_rename = st.columns(2)

        # ➕ NEW CHAT
        with col_new:
            if st.button("➕ New", use_container_width=True):

                new_chat_num = len(st.session_state.history_store) + 1
                new_chat_name_gen = f"Chat {new_chat_num}"

                while new_chat_name_gen in st.session_state.history_store:
                    new_chat_num += 1
                    new_chat_name_gen = f"Chat {new_chat_num}"

                st.session_state.current_chat = new_chat_name_gen
                st.session_state.subject = "New Subject"
                st.session_state.conversation = ""
                st.session_state.chat_history = []

                # 🔥 RESET ALL AI DATA
                st.session_state.summary = ""
                st.session_state.analysis = ""
                st.session_state.reply1 = ""
                st.session_state.reply2 = ""
                st.session_state.reply3 = ""
                st.session_state.translation = ""

                st.session_state.sentiment_gpt = ""
                st.session_state.sentiment_gemini = ""
                st.session_state.sentiment_grok = ""

                st.session_state.image_gpt = ""
                st.session_state.image_gemini = ""
                st.session_state.image_grok = ""

                st.session_state.quiz_gpt = ""
                st.session_state.quiz_gemini = ""
                st.session_state.quiz_grok = ""

                auto_save_chat()
                st.rerun()

        # 💾 SAVE
        with col_save:
            if st.button("💾 Save", use_container_width=True):
                auto_save_chat()

        # 🗑 DELETE
        with col_delete:
            if st.button("🗑 Delete", use_container_width=True):
                chat_to_delete = st.session_state.current_chat

                if chat_to_delete in st.session_state.history_store:
                    del st.session_state.history_store[chat_to_delete]
                    save_history_to_disk(st.session_state.history_store)

                    if st.session_state.history_store:
                        first_chat = list(st.session_state.history_store.keys())[0]
                        chat_data = st.session_state.history_store[first_chat]

                        st.session_state.current_chat = first_chat
                        st.session_state.subject = chat_data.get("subject", "")
                        st.session_state.conversation = chat_data.get("conversation", "")
                        st.session_state.chat_history = chat_data.get("chat_history", [])
                    else:
                        st.session_state.current_chat = "Chat 1"
                        st.session_state.conversation = ""
                        st.session_state.chat_history = []

                    st.rerun()

        # ✏️ RENAME
        with col_rename:
            if st.button("✏️Rename", use_container_width=True):
                old_name = st.session_state.current_chat

                if new_chat_name and new_chat_name != old_name:
                    if new_chat_name not in st.session_state.history_store:

                        if old_name in st.session_state.history_store:
                            st.session_state.history_store[new_chat_name] = \
                                st.session_state.history_store.pop(old_name)

                            save_history_to_disk(st.session_state.history_store)

                        st.session_state.current_chat = new_chat_name
                        st.rerun()
                    else:
                        input_container.error("Chat name already exists!")

    st.write("")

    # 🔥 CHAT LIST (BUTTON UI INSTEAD OF RADIO)
    if st.session_state.history_store:

        chat_names = list(st.session_state.history_store.keys())

        with st.container(height=250):

            for chat_name in chat_names:

                is_active = chat_name == st.session_state.current_chat
                label = f"🟣 {chat_name}" if is_active else f"💬 {chat_name}"

                if st.button(
                    label,
                    key=f"chat_btn_{chat_name}",
                    use_container_width=True
                ):
                    chat_data = st.session_state.history_store[chat_name]

                    # 🔁 LOAD EVERYTHING
                    st.session_state.current_chat = chat_name
                    st.session_state.subject = chat_data.get("subject", "")
                    st.session_state.conversation = chat_data.get("conversation", "")
                    st.session_state.chat_history = chat_data.get("chat_history", [])

                    st.session_state.summary = chat_data.get("summary", "")
                    st.session_state.analysis = chat_data.get("analysis", "")

                    st.session_state.reply1 = chat_data.get("reply1", "")
                    st.session_state.reply2 = chat_data.get("reply2", "")
                    st.session_state.reply3 = chat_data.get("reply3", "")

                    st.session_state.sentiment_gpt = chat_data.get("sentiment_gpt", "")
                    st.session_state.sentiment_gemini = chat_data.get("sentiment_gemini", "")
                    st.session_state.sentiment_grok = chat_data.get("sentiment_grok", "")

                    st.session_state.image_gpt = chat_data.get("image_gpt", "")
                    st.session_state.image_gemini = chat_data.get("image_gemini", "")
                    st.session_state.image_grok = chat_data.get("image_grok", "")

                    st.session_state.quiz_gpt = chat_data.get("quiz_gpt", "")
                    st.session_state.quiz_gemini = chat_data.get("quiz_gemini", "")
                    st.session_state.quiz_grok = chat_data.get("quiz_grok", "")

                    st.session_state.translation = chat_data.get("translation", "")

                    st.rerun()



# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption("")