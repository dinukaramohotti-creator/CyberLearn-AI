import streamlit as st

from agents.cyber_agent import ask_cyber_agent


# Page settings
st.set_page_config(
    page_title="CyberLearn AI",
    page_icon="🛡️",
    layout="centered"
)


# Title
st.title("🛡️ CyberLearn AI")

st.write(
    "Ask cybersecurity questions and learn using "
    "our AI-powered cybersecurity knowledge base."
)


# Create chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Get user question
question = st.chat_input(
    "Ask a cybersecurity question..."
)


# Process the question
if question:

    # Save and display user question
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)


    # Generate AI answer
    with st.chat_message("assistant"):

        with st.spinner(
            "CyberLearn AI is searching the knowledge base..."
        ):

            answer = ask_cyber_agent(question)

        st.markdown(answer)


    # Save AI answer
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )