import streamlit as st
import time
import ollama

# 1. Configure the Streamlit page
st.set_page_config(
    
    page_title="Rohit's Ai ChatBot",
    page_icon="🤖"
)

# 2. Display the chatbot title
st.title("Hello I am a ChatBot developed by Rohit")
st.caption("This ChatBot was developed using Python and was trained using Goople's LLM models to assist, guide and help you with anything."
            "So answers might not be very accurate please be careful with whatever your questions are to or with me.")

message = st.chat_message("assistant")
message.write("Hello, dear Human")

# 3. Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []
    
# 4. Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Accept user input
user_prompt = st.chat_input("Ask me anything...")

# 6. Process the user's message
if user_prompt:

    # Save the user's message
    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    # Display the user's message
    with st.chat_message("user"):
        st.markdown(user_prompt)    

        with st.spinner("Thinking...", show_time=True):
            time.sleep(1)
            try:
                response = ollama.chat(
                    model="gemma3:1b",
                    messages=st.session_state.messages
                )

                bot_reply = response["message"]["content"]

                st.markdown(bot_reply)

                # Save the AI response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": bot_reply
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
