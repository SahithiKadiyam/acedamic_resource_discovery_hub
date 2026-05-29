import streamlit as st
import time

st.title("🤖 AI Doubt Solver")
st.write("Stuck on a tricky concept or exam question? Ask the AI helper below!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.chat_input("Type your academic doubt here (e.g., Explain normal forms in DBMS)...")

if user_question:
    with st.chat_message("user"):
        st.write(user_question)
    st.session_state.chat_history.append({"role": "user", "content": user_question})
    
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        response_placeholder.markdown("🔄 *AI is analyzing your query...*")
        time.sleep(1)
        
        ai_response = f"This is a placeholder response for your question: '{user_question}'. Connect an OpenAI/Gemini API key in the backend code to turn this into a live, real-time AI solver!"
        response_placeholder.write(ai_response)
        
    st.session_state.chat_history.append({"role": "assistant", "content": ai_response})