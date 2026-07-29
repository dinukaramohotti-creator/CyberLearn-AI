import streamlit as st

st.set_page_config(
    page_title="CyberLearn AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ CyberLearn AI")
st.subheader("Your AI Cybersecurity Learning Assistant")

st.write("Learn cybersecurity concepts, ask questions, and test your knowledge.")

st.divider()

question = st.text_input(
    "🔍 Ask a Cybersecurity Question",
    placeholder="Example: What is phishing?"
)

if st.button("Get Answer"):
    st.success("Your answer will appear here in the next milestone.")