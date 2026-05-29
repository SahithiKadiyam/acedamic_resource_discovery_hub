import streamlit as st
import pandas as pd

st.title("📚 SmartStudy Hub")
st.subheader("Your Academic Resource Discovery Engine")
st.write("Explore curriculum-aligned study materials structured cleanly by course requirements.")

@st.cache_data
def load_data():
    data = pd.read_csv("resources.csv")
    for col in data.columns:
        if data[col].dtype == "object":
            data[col] = data[col].str.strip()
    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error("⚠️ Database file 'resources.csv' not found.")
    st.stop()

st.sidebar.header("🔍 Search Filters")
all_courses = sorted(list(df["course"].unique()))
selected_course = st.sidebar.selectbox("Select Course/Subject", ["All"] + all_courses)
search_query = st.sidebar.text_input("🔑 Search by Keyword")

filtered_df = df.copy()
if selected_course != "All":
    filtered_df = filtered_df[filtered_df["course"] == selected_course]
if search_query:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search_query, case=False, na=False) |
        filtered_df["description"].str.contains(search_query, case=False, na=False)
    ]

courses_to_display = all_courses if selected_course == "All" else [selected_course]

for subject in courses_to_display:
    subject_records = filtered_df[filtered_df["course"] == subject]
    if not subject_records.empty:
        st.markdown(f"## 📘 {subject}")
        
        notes_records = subject_records[subject_records["resource_type"] == "Notes"].sort_values(by="title")
        if not notes_records.empty:
            st.markdown("### 📝 Course Study Notes")
            for _, row in notes_records.iterrows():
                col1, col2 = st.columns([5, 1.2])
                with col1:
                    st.markdown(f"**🔹 {row['title']}**")
                    st.caption(row['description'])
                with col2:
                    if st.button(f"📥 Access {row['title'].split()[0]} {row['title'].split()[1]}", key=f"btn_{subject}_{row['title']}"):
                        st.toast(f"✅ Preview loaded!", icon="📄")
        
        papers_records = subject_records[subject_records["resource_type"] == "Previous Year Papers"]
        if not papers_records.empty:
            st.markdown("### 📋 Previous Year Papers")
            for _, row in papers_records.iterrows():
                col1, col2 = st.columns([5, 1.2])
                with col1:
                    st.markdown(f"**📄 {row['title']}**")
                    st.caption(row['description'])
                with col2:
                    if st.button("📥 Access Examination Papers", key=f"btn_{subject}_{row['title']}"):
                        st.toast(f"✅ Loading past sheets!", icon="📝")
        st.markdown("---")