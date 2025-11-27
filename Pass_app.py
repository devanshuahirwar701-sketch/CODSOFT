import streamlit as st
import random
import string

st.title("Password Generator")

# Input from user
length = st.number_input("Enter password length", min_value=1, step=1)

# Generate Password
if st.button("Generate Password"):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    st.success(f"Generated Password: {password}")
