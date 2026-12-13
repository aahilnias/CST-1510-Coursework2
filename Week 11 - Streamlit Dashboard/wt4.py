import streamlit as st
import pandas as pd
left, right = st.columns(2)

left.metric("Online", 11)
right.metric("Offline", 1)


st.set_page_config(page_title="My Dashboard")

data = pd.DataFrame(
    {"Students": [20, 15, 30]},
    index=["Group A", "Group B", "Group C"]
)

st.bar_chart(data)



st.set_page_config(page_title="My Dashboard")

data = pd.DataFrame(
    {"Students": [20, 15, 30]},
    index=["Group A", "Group B", "Group C"]
)

st.bar_chart(data)


st.button("Click me", key="button1")
st.button("Click me", key="button2")

import time

@st.cache_data
def load_data(n):
    time.sleep(2)
    return pd.DataFrame({"Numbers": range(n)})

df = load_data(5)

st.write(df)

