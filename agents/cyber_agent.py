import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


# Project root path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))


# Import RAG retriever
from rag.retrieve import retrieve_documents


# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")


# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Check your .env file."
    )


# Groq client
client = Groq(
    api_key=api_key
)



def ask_cyber_agent(question):

    print("Searching cybersecurity knowledge base...")


    # Retrieve documents from ChromaDB
    results = retrieve_documents(question)


    documents = results["documents"][0]


    # Combine retrieved text
    context = "\n\n".join(documents)


    print("Generating AI response...")


    prompt = f"""

You are CyberLearn AI, a cybersecurity learning assistant.

Answer the question using only the provided cybersecurity documents.

Explain clearly using simple language.

If the answer is not available in the documents,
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


        return response.choices[0].message.content


    except Exception as error:


        return (
            "AI generation failed.\n\n"
            f"Reason:\n{error}\n\n"
            "Retrieved knowledge:\n\n"
            + context
        )




# Test only when running this file directly
if __name__ == "__main__":


    question = "What is phishing and how can we prevent it?"


    answer = ask_cyber_agent(question)


    print("\nQuestion:")
    print(question)


    print("\nCyberLearn AI Answer:")
    print(answer)