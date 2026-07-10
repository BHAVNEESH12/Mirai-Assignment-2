# The Multiverse of Fan ChatBots

An interactive Streamlit web application powered by the Google Gemini 2.5 Flash model that allows users to converse with various dynamic personas. Built as Assignment 2 for the Mirai Internship.

## 🚀 Features
- **Dynamic Persona Switching:** Change personas seamlessly using a sidebar selector.
- **Persistent Chat History:** Uses Streamlit session state management to remember the context of the conversation.
- **Advanced System Instructions:** Leverages the native `google-genai` SDK configurations to enforce precise persona retention.
- **Clean UI/UX:** Styled using Streamlit's native chat UI elements (`st.chat_input` and `st.chat_message`).

## 🛠️ Tech Stack
- **Frontend/Framework:** Streamlit
- **LLM API:** Google GenAI SDK (`gemini-2.5-flash`)
- **Environment Management:** Python-dotenv

