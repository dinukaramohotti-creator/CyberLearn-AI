#  CyberLearn AI

## AI-Powered Cybersecurity Learning Assistant

CyberLearn AI is an AI-powered cybersecurity learning assistant developed using, Python, Streamlit, ChromaDB, Retrieval-Augmented Generation (RAG), and the Groq API.

The system allows users to ask cybersecurity-related questions through a chatbot interface. Instead of answering only from the AI model's general knowledge, CyberLearn AI searches a cybersecurity knowledge base and retrieves relevant information before generating an answer.

The application is designed to provide clear and simple explanations about cybersecurity topics such as:

- Phishing
- Malware
- Firewalls
- Cyber attacks
- Password security
- Social engineering
- Network security
- Other cybersecurity concepts

...............................................................................................................................................

##  Live Streamlit Demo

The deployed CyberLearn AI application is available here:

https://cyberlearn-ai-ndb6rpmpml9ermxahwpshm.streamlit.app/

...............................................................................................................................................

##  Project Objectives

The main objectives of this project are:

1. Develop an AI-powered cybersecurity learning assistant.
2. Use a Retrieval-Augmented Generation (RAG) pipeline.
3. Store cybersecurity knowledge in a vector database.
4. Retrieve relevant information based on user questions.
5. Generate clear and educational answers using an AI model.
6. Provide an easy-to-use chatbot interface using Streamlit.
7. Display the source documents used to generate answers.

...............................................................................................................................................

#  System Architecture

The CyberLearn AI system uses the following architecture:


┌─────────────────────┐
│       User          │
│                     │
│ Asks a cybersecurity│
│ question            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Streamlit App     │
│      app.py         │
│                     │
│ Chatbot User        │
│ Interface           │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Cyber AI Agent    │
│ cyber_agent.py      │
│                     │
│ Creates the prompt  │
│ and manages the AI  │
│ response            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   RAG Retriever     │
│    retrieve.py      │
│                     │
│ Searches for        │
│ relevant knowledge  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│     ChromaDB        │
│                     │
│ Cybersecurity       │
│ document vectors    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│      Groq API       │
│                     │
│ Llama 3.1 8B model  │
│ generates the       │
│ final answer        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   Answer + Sources  │
│                     │
│ Displayed to the    │
│ user in Streamlit   │
└─────────────────────┘

...............................................................................................................................................

## Selected Model

Llama 3.1 8B Instant
Provider: Groq API

Reasons for selecting this model
- Fast response generation
- Easy integration with Python
- Suitable for a student project
- Supports cybersecurity educational questions
- Works well with the RAG pipeline
- Does not require an OpenAI API key

...............................................................................................................................................

## Technology	USed

Python	
Streamlit	
ChromaDB	
Groq API	
Llama 3.1 8B Instant	
Python-Dotenv	
PyPDF	
Git	
GitHub	
Streamlit Community Cloud

...............................................................................................................................................

## Agent Communication Diagram

User
 │
 │ Types a cybersecurity question
 ▼
Streamlit User Interface
 │
 │ Calls ask_cyber_agent(question)
 ▼
CyberLearn AI Agent
 │
 │ Sends the question
 ▼
RAG Retrieval Module
 │
 │ Searches relevant document vectors
 ▼
ChromaDB Vector Database
 │
 │ Returns relevant cybersecurity text
 ▼
CyberLearn AI Agent
 │
 │ Combines:
 │ Question + Retrieved Knowledge
 ▼
Groq API
 │
 │ Llama 3.1 8B generates an answer
 ▼
CyberLearn AI Agent
 │
 │ Returns answer and source information
 ▼
Streamlit User Interface
 │
 ▼
User receives the final answer

...............................................................................................................................................

Retrieval-Augmented Generation (RAG) Pipeline

CyberLearn AI uses a Retrieval-Augmented Generation (RAG) pipeline.

RAG improves AI answers by retrieving relevant information from a knowledge base before asking the language model to generate a response.

The RAG pipeline works as follows:

## Step 1: Add Cybersecurity Documents

Cybersecurity learning documents are added to the project.

These documents contain information about cybersecurity topics such as phishing, malware, cyber attacks, and security methods.

## Step 2: Process the Documents

The documents are processed and divided into smaller text sections.

This makes it easier to search for relevant information.

## Step 3: Store Knowledge in ChromaDB

The processed cybersecurity content is stored in ChromaDB.

ChromaDB is used as the vector database for the project.

## Step 4: User Asks a Question

The user enters a cybersecurity question through the Streamlit chatbot.

Example:

What is phishing and how can we prevent it?

## Step 5: Retrieve Relevant Information

The RAG retrieval module searches ChromaDB and retrieves the most relevant cybersecurity information.

## Step 6: Create the AI Prompt

The CyberLearn AI agent combines:

User Question
+
Retrieved Cybersecurity Knowledge
=
AI Prompt

## Step 7: Generate the Answer

The prompt is sent to the Llama 3.1 8B Instant model through the Groq API.

The model generates a clear and educational answer.

## Step 8: Display the Answer

The final answer and source information are displayed in the Streamlit application.
