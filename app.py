import streamlit as st

# Set page config once at the very top of the entrypoint file
st.set_page_config(page_title="SmartStudy Portal", page_icon="📚", layout="wide")

# --- INITIALIZATION MANAGEMENT ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_password" not in st.session_state:
    st.session_state.current_password = "study123" 
if "user_display" not in st.session_state:
    st.session_state.user_display = "student"

# --- LOGIN SCREEN INTERFACE ---
def show_login_page():
    st.write("")
    st.write("")
    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        st.markdown("<h2 style='text-align: center;'>🔐 SmartStudy Hub Sign In</h2>", unsafe_allow_html=True)
        st.write("Please authenticate using your student account credentials to access the hub.")
        
        with st.form("login_form"):
            username = st.text_input("Username / Email", placeholder="e.g., student")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            submit_button = st.form_submit_button("Sign In", use_container_width=True)
            
            if submit_button:
                if username == st.session_state.user_display and password == st.session_state.current_password:
                    st.session_state.logged_in = True
                    st.success("🎉 Access Granted!")
                    st.rerun()
                else:
                    st.error("❌ Invalid Username or Password. Please try again.")
                    
        st.info(f"💡 **Demo Credentials:**\n* **Username:** `{st.session_state.user_display}` \n* **Password:** `{st.session_state.current_password}` ")

# --- APPLICATION ROUTING LOGIC ---
if not st.session_state.logged_in:
    show_login_page()
else:
    # Build Multi-Page Core Navigation Pages Map
    home_page = st.Page("pages/home.py", title="Home Hub", icon="🏠", default=True)
    ai_page = st.Page("pages/ai_doubts.py", title="Ask AI Doubts", icon="🤖")
    profile_page = st.Page("pages/profile.py", title="My Profile & About", icon="👤")
    password_page = st.Page("pages/reset_pass.py", title="Reset Password", icon="🔑")
    
    # Render Navigation Sidebar Router
    pg = st.navigation([home_page, ai_page, profile_page, password_page])
    
    st.sidebar.markdown(f"### 🤝 Welcome, {st.session_state.user_display}!")
    if st.sidebar.button("🚪 Log Out System", use_container_width=True):
        st.session_state.logged_in = False
        st.rerun()
        
    pg.run()