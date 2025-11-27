import streamlit as st
import random

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(page_title="Rock-Paper-Scissors", page_icon="", layout="centered")

st.title("Rock–Paper–Scissors Game")
st.write("Choose your move below and try to beat the computer!")

# ------------------------------
# Session State for Scorekeeping
# ------------------------------
if "user_score" not in st.session_state:
    st.session_state.user_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

if "round_result" not in st.session_state:
    st.session_state.round_result = ""

# ------------------------------
# Choices
# ------------------------------
choices = ["rock", "paper", "scissors"]

# ------------------------------
# User Input
# ------------------------------
st.subheader("Make Your Choice:")
user_choice = st.radio("Select an option:", choices, horizontal=True)

# ------------------------------
# Play Button
# ------------------------------
if st.button("Play Round"):

    computer_choice = random.choice(choices)

    # Game Logic
    if user_choice == computer_choice:
        st.session_state.round_result = "It's a Tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        st.session_state.round_result = "You Win!"
        st.session_state.user_score += 1
    else:
        st.session_state.round_result = "You Lose!"
        st.session_state.computer_score += 1

    # Show Choices
    st.write("---")
    st.write(f"🧑 **You Chose:** `{user_choice}`")
    st.write(f"💻 **Computer Chose:** `{computer_choice}`")

    # Show Result
    st.subheader(st.session_state.round_result)

# ------------------------------
# Scoreboard
# ------------------------------
st.write("---")
st.subheader("Scoreboard")
col1, col2 = st.columns(2)
col1.metric("You", st.session_state.user_score)
col2.metric("Computer", st.session_state.computer_score)

# ------------------------------
# Reset Button
# ------------------------------
if st.button("Reset Game "):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.round_result = ""
    st.success("Game has been reset!")

# ------------------------------
# Footer
# ------------------------------
st.write("---")
st.caption("Developed with using Streamlit")
