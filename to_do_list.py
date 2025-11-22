import streamlit as st
st.title("Simple To Do List")

if "tasks" not in st.session_state:
	st.session_state.tasks=[]

new_task = st.text_input("Enter a task:")

if st.button("Add Task"):
	st.session_state.tasks.append(new_task)

st.subheader("Your Tasks:")
for task in st.session_state.tasks:
	st.markdown("- " + task)