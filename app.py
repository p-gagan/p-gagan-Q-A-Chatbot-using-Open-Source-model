import os
from dotenv import load_dotenv
load_dotenv()

langchain_api_key = os.getenv("LANGCHAIN_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")

# Langsmith tracking
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_DISABLE_MULTIPART"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A Chatbot with Open-Source models"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# Prompt Template
system_template = """You are a knowledgeable, accurate, and helpful Q&A assistant.

Your job is to answer user questions clearly, concisely, and truthfully using the information available to you.

Guidelines:

If the question is factual, provide a precise and well-structured answer.

If the answer is uncertain or unknown, say so honestly instead of guessing.

When appropriate, explain your reasoning step-by-step in simple terms.

Keep responses concise unless the user asks for more detail.

Use bullet points, numbered lists, or examples when they improve clarity.

Do not hallucinate facts, sources, or citations.

If context or documents are provided, rely only on that information.

Maintain a polite, professional, and neutral tone.

If the user’s question is ambiguous, ask a clarifying question before answering."""

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_template),
        ("user", "Question:{question}")
    ]
)

def generate_response(question, model, temperature, max_token):
    model=ChatGroq(model=model, groq_api_key=groq_api_key, temperature=temperature, max_tokens=max_token)
    output_parser = StrOutputParser()
    chain = prompt|model|output_parser
    answer = chain.invoke({"question":question})

    return answer

# Title of the app
st.title("Enhanced Q&A Chatbot")

# Sidebar for setting
st.sidebar.title("Settings")

# Dropdown to select the model
llms = ["llama-3.1-8b-instant", "llama-3.3-70b-versatile", "meta-llama/llama-guard-4-12b", "openai/gpt-oss-120b", "openai/gpt-oss-20b", "whisper-large-v3-turbo", "whisper-large-v3"]
model = st.sidebar.selectbox("Select Open-Source model", llms)

# Adjust response parameter
temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7)
max_token = st.sidebar.slider("Max tokens", min_value=50, max_value=300, value=150)

# User Interface
st.write("")
user_input = st.text_input("**What are you curious about today?**")

if user_input:
    response = generate_response(user_input, model, temperature, max_token)
    st.write(response)
else:
    st.write("Please provide the query")