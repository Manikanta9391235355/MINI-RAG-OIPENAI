import streamlit as st
from rag import generate_answer

# -------- PAGE CONFIG --------
st.set_page_config(
    page_title="Healthcare RAG Assistant",
    page_icon="🩺",
    layout="centered"
)

# -------- CUSTOM STYLING --------
st.markdown("""
<style>
body {
    background-color: #f4f6f9;
}
.title {
    text-align: center;
    color: #0f4c75;
    font-size: 34px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    color: #3282b8;
    font-size: 18px;
    margin-bottom: 30px;
}
.answer-box {
    background-color: #aaaaaa;
    padding: 20px;
    border-radius: 10px;
    border-left: 6px solid #1b9aaa;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    font-size: 16px;
}
.footer {
    text-align: center;
    color: #888;
    font-size: 13px;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# -------- MAIN UI --------
st.markdown("<div class='title'>🩺 Healthcare RAG Assistant</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI-powered healthcare question answering</div>", unsafe_allow_html=True)

query = st.text_input(
    "💬 Ask your healthcare question",
    placeholder="Example: What are the symptoms of diabetes?"
)

# -------- ANSWER SECTION --------
if query:
    with st.spinner("🧠 Generating answer..."):
        result = generate_answer(query)

        # Handle both return types safely
        answer = result[0] if isinstance(result, tuple) else result

    if answer:
        st.markdown("### ✅ Answer")
        st.markdown(
            f"<div class='answer-box'>{answer}</div>",
            unsafe_allow_html=True
        )
    else:
        st.warning("No answer generated. Please try another question.")

# -------- FOOTER --------
st.markdown(
    "<div class='footer'>⚠️ For educational purposes only. Not medical advice.</div>",
    unsafe_allow_html=True
)
