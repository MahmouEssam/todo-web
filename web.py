import streamlit as st
import functions as func

todos = func.get_todos(r"C:\Users\erama\OneDrive\Desktop\web_app\tasks.txt")

def add_todo():
    todo = st.session_state["new_todo"]
    todos.append(todo + "\n")
    func.write_todos(todos ,r"C:\Users\erama\OneDrive\Desktop\web_app\tasks.txt")
    st.session_state["new_todo"] = ""



st.title("My Todo App")
st.subheader('This My Todo App')
st.write("This App To Improve Your Productivity")

st.subheader('These are your tasks:')
for index, todo in enumerate(todos):
    checks = st.checkbox(f"{todo.title()}.",key=todo)
    if checks:
        todos.pop(index)
        func.write_todos(todos ,r"C:\Users\erama\OneDrive\Desktop\web_app\tasks.txt")
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Add New Todo...",
              on_change=add_todo , key="new_todo")

# streamlit run web_app\web.py
# python -m streamlit run web_app\web.py

# st.session_state