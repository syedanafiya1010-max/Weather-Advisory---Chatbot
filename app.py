"""
Simple Weather Advisory Chatbot
Stack: Python + JSON (data) + Streamlit (UI)

How it works:
1. weather_data.json stores mock weather info for a few cities.
2. User types a city name (or a sentence containing it) in the chat box.
3. We look up the city, then generate a simple advisory message based on
   temperature/condition/humidity rules.
4. Everything is shown as a chat conversation using Streamlit's chat elements.
"""

import json
import streamlit as st

# ---------- 1. Load data ----------
with open("weather_data.json", "r") as f:
    WEATHER_DATA = json.load(f)


# ---------- 2. Advisory logic ----------
def get_advisory(info: dict) -> str:
    """Return a simple advisory string based on weather info."""
    tips = []
    condition = info["condition"].lower()
    temp = info["temp_c"]
    humidity = info["humidity"]

    if condition == "rainy":
        tips.append("Carry an umbrella or raincoat.")
    if condition == "snowy":
        tips.append("Wear warm layers, roads may be slippery.")
    if condition == "sunny" and temp >= 35:
        tips.append("Stay hydrated and avoid the sun between 12–4 PM.")
    if condition == "cloudy":
        tips.append("Pleasant weather, good day for outdoor plans.")
    if humidity >= 80:
        tips.append("High humidity, expect it to feel warmer than it is.")
    if temp <= 15:
        tips.append("It's chilly, keep a jacket handy.")

    if not tips:
        tips.append("Weather looks normal, no special precautions needed.")

    return " ".join(tips)


def find_city(user_text: str):
    """Find a known city name mentioned anywhere in the user's message."""
    user_text = user_text.lower()
    for city in WEATHER_DATA:
        if city in user_text:
            return city
    return None


def bot_reply(user_text: str) -> str:
    city = find_city(user_text)

    if city is None:
        known_cities = ", ".join(c.title() for c in WEATHER_DATA)
        return (
            "I couldn't find that city in my data. "
            f"Try one of these: {known_cities}."
        )

    info = WEATHER_DATA[city]
    advisory = get_advisory(info)

    return (
        f"**{city.title()}** — {info['condition']}, "
        f"{info['temp_c']}°C, humidity {info['humidity']}%.\n\n"
        f"🧭 Advisory: {advisory}"
    )


# ---------- 3. Streamlit UI ----------
st.set_page_config(page_title="Weather Advisory Chatbot", page_icon="⛅")
st.title("⛅ Weather Advisory Chatbot")
st.caption("Ask about a city's weather, e.g. \"How's the weather in Mumbai?\"")

# Keep chat history across reruns
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! Which city's weather would you like to check?"}
    ]

# Render past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input box
user_input = st.chat_input("Type a city name...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate and show bot response
    reply = bot_reply(user_input)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
