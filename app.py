import streamlit as st

from agents.cyber_agent import ask_cyber_agent


# Page 
st.set_page_config(
    page_title="CyberLearn AI",
    page_icon="",
    layout="centered"
)


st.sidebar.title(" CyberLearn AI")

st.sidebar.write(
    "Your cybersecurity learning assistant"
)


st.sidebar.subheader("Example Questions")

examples = [
    "What is phishing?",
    "Explain malware",
    "What is a firewall?",
    "How to protect against cyber attacks?"
]


for example in examples:
    st.sidebar.write(
        "• " + example
    )


if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []

    st.rerun()



st.title(" CyberLearn AI")

st.write(
    "Ask cybersecurity questions and learn using "
    "our AI-powered cybersecurity knowledge base."
)



if "messages" not in st.session_state:

    st.session_state.messages = []



for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )



question = st.chat_input(
    "Ask a cybersecurity question..."
)



if question:


    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )


    with st.chat_message("user"):

        st.markdown(question)



    with st.chat_message("assistant"):


        with st.spinner(
            " Searching cybersecurity knowledge base..."
        ):

            answer = ask_cyber_agent(question)



        st.markdown(answer)



    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )