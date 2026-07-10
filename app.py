import os
from dotenv import load_dotenv
from google import genai
import streamlit as st

load_dotenv()

client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="Multiverse of Fan ChatBots", layout="centered")
st.title("The Multiverse of Fan ChatBots")
st.caption("Switch personas on the fly and chat with ultimate fans or personalities!")

with st.sidebar:
    st.header("Settings")
    personality = st.selectbox(
        "Who do you want to talk to?", 
        [
            "A crazy Virat Kohli Fan",  
            "A crazy MS Dhoni fan", 
            "A crazy Narendra Modi fan", 
            "A crazy Rahul Gandhi fan"
        ]
    )

    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

user_message = st.text_input("Draft your message here")

if st.button("SEND"):
    if user_message:
        ai_instruction = f"You are Acting like {personality}.Respond to the messange sent by the user staying completely in character: {user_message}"
        
        with st.spinner(f"Sending your message to {personality}....."):
            response = client.models.generate_content(
                model = "gemini-2.5-flash",
                contents = ai_instruction
            )

            st.success(f"Message Recieved from {personality}!")
            st.write(response.text)
    else:
        st.warning("Please type a message first")