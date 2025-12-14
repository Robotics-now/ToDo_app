import streamlit as st
from func import r_wFromFile

todos = r_wFromFile()

def addwebtodo():
    todo = st.session_state['newtodo']
    todos.append(todo + '\n')
    r_wFromFile("w", todos)

st.title("My todos App")
st.subheader("Welcome to the Web Page")
st.write("This app is to increase your productivity")

for todo in todos:
    st.checkbox(todo)

st.text_input(label="Enter a todo:", placeholder="Add new todo...", 
              on_change=addwebtodo, key='newtodo')