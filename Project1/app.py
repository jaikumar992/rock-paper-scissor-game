import streamlit as st
import random

st.title("🎮 Rock Paper Scissor Game")

item_list = ["rock", "paper", "scissor"]

user_choice = st.selectbox(
    "Choose your move:",
    item_list
)

if st.button("Play"):
    comp_choice = random.choice(item_list)

    st.write(f"👤 Your choice: {user_choice}")
    st.write(f"💻 Computer choice: {comp_choice}")

    if user_choice == comp_choice:
        st.success("It's a Tie!")

    elif (
        (user_choice == "rock" and comp_choice == "scissor") or
        (user_choice == "paper" and comp_choice == "rock") or
        (user_choice == "scissor" and comp_choice == "paper")
    ):
        st.success("🎉 You Win!")

    else:
        st.error("😢 You Lose!")