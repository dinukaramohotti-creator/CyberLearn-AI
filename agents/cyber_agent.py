import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


# Add the project root folder to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


# Import the RAG retrieval function
from rag.retrieve import retrieve_documents


# Load the .env file from the project root
load_dotenv(PROJECT_ROOT / ".env")


# Get the Groq API key
api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise ValueError(
        "GROQ_API_KEY was not found. "
        "Check your .env file."
    )


# Create Groq client
client = Groq(
    api_key=api_key
)


def ask_cyber_agent(question):

    print("Searching cybersecurity knowledge base...")

    # Retrieve relevant documents from ChromaDB
    results = retrieve_documents(question)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    # Combine retrieved documents
    context = "\n\n".join(documents)

    print("Generating AI response...")

    prompt = f"""
You are CyberLearn AI, a helpful cybersecurity learning assistant.

Answer the user's question using only the cybersecurity
knowledge provided below.

Explain the answer clearly using simple language.

If the answer is not available in the provided knowledge,
say:

"I could not find this information in my knowledge base."

Knowledge:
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
                    "content": (
                        "You are an expert cybersecurity tutor. "
                        "Give clear, accurate, educational answers."
                    )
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
            "\nAI generation failed.\n\n"
            f"Reason:\n{error}\n\n"
            "Retrieved knowledge:\n\n"
            + "\n\n".join(documents)
        )


if __name__ == "__main__":

    question = "What is phishing and how can we prevent it?"

    answer = ask_cyber_agent(question)

    print("\nQuestion:")
    print(question)

    print("\nCyberLearn AI Answer:")
    print(answer)