import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))


from rag.retrieve import retrieve_documents


load_dotenv(PROJECT_ROOT / ".env")


api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    try:
        import streamlit as st
        api_key = st.secrets["GROQ_API_KEY"]

    except Exception:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to Streamlit Secrets."
        )


client = Groq(
    api_key=api_key
)



def ask_cyber_agent(question):

    print("Searching cybersecurity knowledge base...")


    results = retrieve_documents(question)


    documents = results["documents"][0]

    metadatas = results["metadatas"][0]



    context = "\n\n".join(documents)


    print("Generating AI response...")


    prompt = f"""

You are CyberLearn AI, a cybersecurity learning assistant.

Answer the question using only the cybersecurity
knowledge provided below.

Explain clearly using simple language.

If the answer is not available in the knowledge base,
say:

"I could not find this information in my knowledge base."


Cybersecurity Knowledge:

{context}


Question:

{question}


Answer:

"""


    try:

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[

                {
                    "role": "system",
                    "content":
                    "You are an expert cybersecurity tutor."
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.2,

            max_tokens=500
        )


        answer = response.choices[0].message.content



        sources = []


        for metadata in metadatas:

            if metadata:

                source = metadata.get(
                    "source",
                    "Unknown"
                )

                sources.append(source)



        unique_sources = list(set(sources))


        source_text = "\n\n### Sources:\n"


        for source in unique_sources:

            source_text += f"- {source}\n"



        return answer + source_text



    except Exception as error:


        return (
            "AI generation failed.\n\n"
            f"Reason:\n{error}\n\n"
            "Retrieved knowledge:\n\n"
            + context
        )



if __name__ == "__main__":


    question = "What is phishing and how can we prevent it?"


    answer = ask_cyber_agent(question)


    print("\nQuestion:")
    print(question)


    print("\nCyberLearn AI Answer:")
    print(answer)