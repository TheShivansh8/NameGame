import streamlit as st

st.set_page_config(page_title="Name Reverser", page_icon="🔁", layout="centered")

st.title("🔁 Name Reverser Game")

# Input field
name = st.text_input("Enter your name:")

# When user hits button
if st.button("Reverse It!"):
    if name.strip():
        reversed_name = name[::-1]
        st.success(f"🎯 Reversed Name: {reversed_name}")
    else:
        st.warning("⚠️ Please enter a valid name before hitting reverse.")

# Small twist — bonus mode
if name:
    st.caption(f"Fun fact: Your name has {len(name)} characters.")
