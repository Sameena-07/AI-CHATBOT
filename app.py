import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="AI Chatbot by Sameena",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
    <style>
    .main { background-color: #f5f7fb; }
    .stChatMessage { border-radius: 12px; }
    </style>
""", unsafe_allow_html=True)

st.title("🤖 AI Chatbot")
st.markdown("**Powered by Groq AI (Llama 3)** | Built with Python & Streamlit")
st.divider()

st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("Enter your **FREE Groq API Key** below:")

api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    placeholder="Paste your Groq API key here..."
)

st.sidebar.markdown("---")
st.sidebar.markdown("👩‍💻 Made by **Sameena S**")
st.sidebar.markdown("🎓 B.E CSE | Velammal Engineering College")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    if not api_key:
        st.warning("⚠️ Please enter your FREE Groq API Key in the sidebar!")
        st.stop()

    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    try:
        client = Groq(api_key=api_key)

        messages = [
            {
                "role": "system",
                "content": "You are a helpful, friendly, and smart AI assistant. Answer clearly and concisely."
            }
        ]

        for msg in st.session_state.chat_history:
            messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=1024,
            temperature=0.7
        )

        ai_reply = response.choices[0].message.content

    except Exception as e:
        ai_reply = f"❌ Error: {str(e)}"

    with st.chat_message("assistant"):
        st.markdown(ai_reply)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": ai_reply
    })

if st.session_state.chat_history:
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

