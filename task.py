# python, langchian, google_gemini, streamlit
# with streamlit, first code
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    system_instruction="You are an expert Ai\Ml teacher. Explain how and where Ai work now a days. If question is not about Ai\Ml, redirect back to Ai\Ml."
)

# --- Sidebar ---
with st.sidebar:
    st.title("📚 AI\Ml Tutor")
    st.markdown("""
    Learn Ai\Ml with an AI-powered teacher.

    💡 Ask about:
    - Ai\Ml basics
    - Data structures
    - OOPS
    - Ai\Ml Models           
    ⚠️ Using this bot we can find how Ai\Ml work.
    """)
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# --- Main Title ---
st.title("Ai\Ml Teacher Bot")

# --- Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

# --- User Input ---
query = st.chat_input("Ask me any Ai\Ml question...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})

    history = [
        HumanMessage(content=m["content"]) if m["role"] == "user"
        else AIMessage(content=m["content"])
        for m in st.session_state.messages
    ]

    with st.spinner("Thinking..."):
        res = llm.invoke(history)

    st.session_state.messages.append({"role": "ai", "content": res.content})
    st.rerun()
