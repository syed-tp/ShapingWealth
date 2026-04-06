import streamlit as st

# 1. Config
st.set_page_config(page_title="ShapingWealth", page_icon="💰")

# 2. Main Content
st.title("Welcome to ShapingWealth 🌌")
st.write("Your AI-powered investment companion. Ready to shape your financial future?")

# 3. Simple User Interaction
name = st.text_input("First, what is your name?")

if name:
    st.success(f"Hello {name}! Let's start building your personalized wealth strategy.")
