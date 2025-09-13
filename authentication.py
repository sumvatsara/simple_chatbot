import streamlit as st

def login():
    st.title("Login")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if (username == "user1" and password == "secret1") or \
               (username == "user2" and password == "secret2"):
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password")

def logout():
    if st.button("Logout"):
        for key in list(st.session_state.keys()):
            if key != 'logged_in':
                del st.session_state[key]
        st.session_state.logged_in = False
        st.rerun()
