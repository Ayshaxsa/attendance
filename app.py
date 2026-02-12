import streamlit as st
import pandas as pd
import random

# Load dataset
students_df = pd.read_csv("students.csv")

# Initialize attendance in session state
if "attendance" not in st.session_state:
    st.session_state.attendance = {name: False for name in students_df["Name"]}

st.set_page_config(page_title="Celebrity Attendance Tracker", page_icon="🎓")
st.title("🎓 Celebrity Attendance Tracker")
st.write("Mark attendance for today’s class!")

# Display students with photos and checkboxes
for index, row in students_df.iterrows():
    col1, col2 = st.columns([1, 3])
    with col1:
        st.image(row["Photo"], width=70)
    with col2:
        st.session_state.attendance[row["Name"]] = st.checkbox(row["Name"], value=st.session_state.attendance[row["Name"]])

# Submit button
if st.button("Submit Attendance"):
    present = [name for name, val in st.session_state.attendance.items() if val]
    absent = [name for name, val in st.session_state.attendance.items() if not val]
    
    st.subheader("✅ Present")
    for name in present:
        st.success(f"{name} is present! {random.choice(['🎉', '👏', '😎'])}")
    
    st.subheader("❌ Absent")
    for name in absent:
        st.error(f"{name} is absent 😢")
    
    st.info(f"Total Present: {len(present)} / {len(students_df)}")
