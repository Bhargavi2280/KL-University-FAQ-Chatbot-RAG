
import streamlit as st
from rag_pipeline import generate_answer

st.set_page_config(
    page_title="KL University FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 1rem;
}

.main-title {
    text-align: center;
    font-size: 30px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #A5B4C8;
    margin-bottom: 25px;
}

.welcome {
    background: #242633;
    padding: 16px;
    border-radius: 12px;
    text-align: center;
    margin-bottom: 25px;
}

.footer {
    text-align: center;
    color: #9CA3AF;
    font-size: 13px;
    margin-top: 25px;
    padding: 15px;
    border-top: 1px solid #393939;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🎓 KL University FAQ Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your smart assistant for KL University information</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="welcome">
    Welcome! Ask questions about admissions, academics,
    programs, campus facilities, fees and more.
</div>
""", unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display all previous messages FIRST
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Input form AFTER conversation
with st.form("chat_form", clear_on_submit=True):
    question = st.text_input(
        "Question",
        placeholder="Type your question here...",
        label_visibility="collapsed"
    )

    submitted = st.form_submit_button("Send", use_container_width=True)

# Process new question
if submitted and question.strip():

    st.session_state.messages.append({
        "role": "user",
        "content": question.strip()
    })

    with st.spinner("Searching university information..."):
        answer = generate_answer(question.strip())

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    # Refresh so both messages appear above the input
    st.rerun()

# Developer footer at the bottom
st.markdown("""
<div class="footer">
    <strong>Developed by Budiga Bhargavi</strong><br>
    2023-27
</div>
""", unsafe_allow_html=True)
