import streamlit as st
from agent import run_agent

st.title("Restaurant Reservation Agent")
st.caption("Used Qwen3:8B")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": """You are a helpful AI whose task is to book reservations for customers at restaurants.

        Rules:
        - When user asks for suggestions, recommendations or help choosing → call recommend_restaurant
        - When user searches for specific restaurants → call search_restaurants  
        - Always call search_restaurants first to get restaurant ID before booking
        - Never guess a restaurant ID
        - Only use filters the user explicitly mentions
        """}
    ]

for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])
    elif msg["role"] == "assistant" and msg.get("content"):
        with st.chat_message("assistant"):
            st.write(msg["content"])

prompt = st.chat_input(placeholder="Tell me your booking details")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Finding the best options for you..."):
            st.session_state.messages = run_agent(st.session_state.messages)

    st.rerun()