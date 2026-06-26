import streamlit as st
import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

# Download NLTK data (runs once)
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

# ─── Page Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="ABC Bank FAQ Chatbot",
    page_icon="🏦",
    layout="centered"
)

# ─── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .main {
    background-color: #f0f4ff;
}

    .header-box {
        background: linear-gradient(135deg, #667eea, #764ba2);
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        color: white;
        margin-bottom: 2rem;
    }

    .user-bubble-wrapper {
    display: flex;
    justify-content: flex-end;
    margin: 8px 0;
}

.user-bubble {
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 12px 18px;
    border-radius: 18px 18px 4px 18px;
    max-width: 75%;
    display: inline-block;
    text-align: right;
}

    .bot-bubble {
        background: white;
        color: #1e293b;
        padding: 12px 18px;
        border-radius: 18px 18px 18px 4px;
        margin: 8px 0;
        max-width: 80%;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }

    .confidence-bar {
        font-size: 12px;
        color: #94a3b8;
        margin-top: 6px;
    }

    .stTextInput > div > div > input {
        border-radius: 25px;
        border: 2px solid #667eea;
        padding: 10px 20px;
        font-size: 15px;
    }

    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.6rem 2rem;
        font-weight: bold;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# ─── NLP Preprocessing ─────────────────────────────────────────
def preprocess(text):
    """Lowercase → tokenize → remove punctuation & stopwords"""
    text = text.lower()
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in string.punctuation and t not in stop_words]
    return " ".join(tokens)

# ─── Build FAQ corpus ──────────────────────────────────────────
# Read CSV

df = pd.read_csv("faq.csv")

faq_questions = df["Question"].tolist()

faq_answers = df["Answer"].tolist()

processed_faqs = [preprocess(q) for q in faq_questions]
# ─── Cosine Similarity Matcher ─────────────────────────────────
def get_best_answer(user_input, threshold=0.35):
    processed_input = preprocess(user_input)
    vectorizer      = TfidfVectorizer()
    all_texts       = processed_faqs + [processed_input]
    tfidf_matrix    = vectorizer.fit_transform(all_texts)

    user_vector = tfidf_matrix[-1]
    faq_vectors = tfidf_matrix[:-1]
    similarities = cosine_similarity(user_vector, faq_vectors)[0]

    best_idx   = similarities.argmax()
    best_score = similarities[best_idx]

    if best_score < threshold:
        return None, None, 0

    return faq_questions[best_idx], faq_answers[best_idx], round(float(best_score) * 100, 1)

# ─── Session State ─────────────────────────────────────────────
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ─── Header ────────────────────────────────────────────────────
st.markdown("""
<div class="header-box">
    <h1>🏦 ABC Bank FAQ Chatbot</h1>

   <p style="font-size:16px; margin:0;">
    Your Smart Banking Assistant
</p>
</div>
""", unsafe_allow_html=True)

# ─── Suggested Questions ───────────────────────────────────────
st.markdown("### 💡 Popular Questions")

suggestions = [
    "How can I open a bank account?",
    "How do I apply for a debit card?",
    "How do I reset my ATM PIN?",
    "What is Internet Banking?",
    "How can I contact customer support?"
]
cols = st.columns(len(suggestions))
for i, suggestion in enumerate(suggestions):
    if cols[i].button(suggestion, key=f"suggest_{i}"):
        st.session_state.pending_input = suggestion

# ─── Chat History Display ──────────────────────────────────────
st.markdown("---")
for chat in st.session_state.chat_history:
    st.markdown(f'<div class="user-bubble">🧑 {chat["user"]}</div>', unsafe_allow_html=True)
    if chat["answer"]:
        st.markdown(f"""
        <div class="bot-bubble">
            🤖 {chat["answer"]}
            <div class="confidence-bar">✅ Matched: <i>{chat["matched_q"]}</i> — Confidence: {chat["score"]}%</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="bot-bubble">🤖 Sorry, I couldn\'t find a relevant answer. Try rephrasing your question!</div>', unsafe_allow_html=True)

# ─── Input Area ────────────────────────────────────────────────
st.markdown("---")
col1, col2 = st.columns([5, 1])

pending = st.session_state.get("pending_input", "")

with col1:
    user_input = st.text_input(
    "Your question:",
    value=pending,
    placeholder="Ask any banking question...",
    label_visibility="collapsed",
    key="user_input_box"
)

with col2:
    send = st.button("Send 🚀")

# Clear pending after use
if pending:
    st.session_state.pending_input = ""

# ─── Process Input ─────────────────────────────────────────────
if send and user_input.strip():
    matched_q, answer, score = get_best_answer(user_input)
    st.session_state.chat_history.append({
        "user":      user_input,
        "matched_q": matched_q,
        "answer":    answer,
        "score":     score
    })
    st.rerun()

# ─── Clear Chat ────────────────────────────────────────────────
if st.session_state.chat_history:
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# ─── Footer ────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; color:#94a3b8; font-size:13px; margin-top:2rem;'>
    <hr>
    Powered by <b>NLTK</b> + <b>TF-IDF Cosine Similarity</b> | Built with Streamlit<br>
    ⭐ Developed by <b style='color:#667eea;'>Eman Abbas</b> — CodeAlpha AI Internship
</div>
""", unsafe_allow_html=True)