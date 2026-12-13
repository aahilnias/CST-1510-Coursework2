import streamlit as st

st.title("Aahil web")
st.write("this is a app.")
st.write("good app")
st.write("This line...")
st.write("...comes after the one above, exactly like the code.")
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1



st.write("Total:", st.session_state.count)

