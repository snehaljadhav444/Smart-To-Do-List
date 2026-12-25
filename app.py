import streamlit as st

st.title("Smart To-Do List")
st.write("Manage your tasks with priority!")

task = st.text_input("Enter Your Task")
priority = st.selectbox("Select Priority", ["Urgent", "Normal", "Later"])

if st.button("Add Task"):
    if task:
        st.success(f"Added: {task} - Priority: {priority}")
    else:
        st.warning("Please enter a task first!")

st.subheader("Today's Tasks Example:")
st.checkbox("Complete Python Assignment - Urgent")
st.checkbox("Revise ML Notes - Normal")
st.checkbox("Clean Room - Later")

st.write("Progress: 1 / 3 Tasks Completed")