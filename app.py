
import streamlit as st
import ollama

# Page Configuration
st.set_page_config(
    page_title="Ollama AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-title {
    text-align: center;
    color: #1e40af;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}

.stChatMessage {
    background-color: white;
    border-radius: 12px;
    padding: 15px;
    border: 1px solid #e2e8f0;
}

.stChatInput {
    border-radius: 12px;
}

[data-testid="stSidebar"] {
    background-color: #eaf1ff;
}

</style>
""", unsafe_allow_html=True)


# Ollama Model
model_name = "llama3.2:latest"


# Function to call Ollama
def ask_ollama(question):

    response = ollama.chat(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


# Header
st.markdown(
    '<div class="main-title">🤖 Ollama AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Personal AI Assistant Powered by Llama 3.2</div>',
    unsafe_allow_html=True
)

st.write("")


# Sidebar
with st.sidebar:

    st.title("⚙️ Settings")

    st.success("Model: Llama 3.2")

    st.markdown("---")

    st.subheader("About")

    st.write(
        "This AI chatbot uses Ollama and Llama 3.2 "
        "to answer your questions locally."
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


# Welcome Message
if not st.session_state.messages:

    st.info(
        "👋 Hello! I am your AI assistant. "
        "Ask me anything!"
    )


# Display Previous Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# User Input
user_question = st.chat_input("💬 Type your message here...")


if user_question:

    # Show User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)


    # Generate AI Response
    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            try:

                answer = ask_ollama(user_question)

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:

                st.error(f"Error: {e}")

                st.warning(
                    "Please check whether Ollama is running "
                    "and Llama 3.2 is installed."
                )
