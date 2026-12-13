import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "name": ["Aisha", "Omar", "Sara",],
    "device": ["Laptop", "Phone", "Laptop"],
    "sold":[23,45,54]
})

st.dataframe(df) 


df["sold"] = pd.to_numeric(
    df["sold"], errors="coerce"
).fillna(0)


flagged_count = (df["sold"] > 0).sum()

st.metric("Flagged rows", int(flagged_count))

if flagged_count == 0:
    st.success("No rows are flagged.")
else:
    st.warning(f"{flagged_count} rows need attention.")

threshold = st.slider(
    "Minimum sales",
    min_value=int(df["sold"].min()),
    max_value=int(df["sold"].max()),
    value=int(df["sold"].min())
)

filtered = df[df["sold"] >= threshold]

st.dataframe(filtered)

search_name = st.text_input("Search by name")

filtered = df[
    df["name"].str.contains(
        search_name,
        case=False,
        na=False
    )
]

st.dataframe(filtered)
