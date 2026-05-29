import streamlit as st

st.title("👤 Student Profile & About")

col1, col2 = st.columns([1, 2])
with col1:
    st.markdown("### 🎓 Account Info")
    st.write(f"**Username:** `{st.session_state.get('user_display', 'student')}`")
    st.write("**Account Type:** Premium Student Access")
    st.write("**Status:** Active")
    
with col2:
    st.markdown("### ℹ️ About SmartStudy Hub")
    st.info(
        "**Project Name:** SmartStudy Hub\n\n"
        "**Problem Statement:** Exam week arrives, and resources are scattered everywhere.\n\n"
        "**Solution:** This application provides an engineered discovery system designed to seamlessly map out curriculum materials into organized modules."
    )