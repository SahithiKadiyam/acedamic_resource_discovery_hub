import streamlit as st

st.title("🔑 Reset Password")
st.write("Update your secure portal authentication credentials.")

with st.form("reset_form"):
    current_pass = st.text_input("Current Password", type="password")
    new_pass = st.text_input("New Password", type="password")
    confirm_pass = st.text_input("Confirm New Password", type="password")
    submit = st.form_submit_button("Update Password", use_container_width=True)
    
    if submit:
        if current_pass != st.session_state.current_password:
            st.error("❌ The current password you entered is incorrect.")
        elif new_pass != confirm_pass:
            st.error("❌ New Password and Confirm Password do not match.")
        elif len(new_pass) < 4:
            st.error("❌ New password must be at least 4 characters long.")
        else:
            st.session_state.current_password = new_pass
            st.success("🎉 Password updated successfully!")