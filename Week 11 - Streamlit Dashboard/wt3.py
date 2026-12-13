import streamlit as st
def login(username, password, users):
    hashed = users.get(username)

    if hashed is None:
        return False

    return bcrypt.checkpw(password.encode(), hashed)
with st.form("my_form"):
    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age")

    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Hello {name}, you are {age} years old!")

import bcrypt

users = {}


username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Register"):
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    users[username] = hashed
    st.success("Registration successful!")

login_username = st.text_input("Login username")
login_password = st.text_input("Login password", type="password")

if st.button("Login"):
    if login(login_username, login_password, users):
        st.success("Login successful!")
    else:
        st.error("Invalid username or password")


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please log in to see this page.")
    st.stop()

st.title("Protected Dashboard")
st.success("Welcome to your dashboard!")
def require_login():
    if not st.session_state.get("logged_in", False):
        st.warning("Please log in first: go to the Home page and log in.")
        st.stop()