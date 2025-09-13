import streamlit as st
from authentication import login, logout
from interface import chat_interface

def main():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:
        login()
    else:
        st.title("Welcome to the Chatbot")
        logout()
        chat_interface()

if __name__ == "__main__":
    main()
