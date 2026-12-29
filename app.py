
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# 1. Load environment variables
load_dotenv()

# 2. Get Gemini API key
api_key = os.getenv("GEMINI_API_KEY")

# 3. Configure the webpage
st.set_page_config(
    page_title="LearnMate AI",
    page_icon="📚",
    layout="centered"
)

# 4. Application heading
st.title("📚 LearnMate AI")
st.subheader("Your Personal AI Learning Assistant")

st.write(
    "Welcome to LearnMate AI! "
    "Ask any educational question and "
    "get an easy-to-understand explanation."
)

# 5. Check API key
if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# 6. Connect to Gemini
client = genai.Client(api_key=api_key)

# 7. Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 8. Display previous conversations
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 9. Get student question
question = st.chat_input("Ask your question here...")

# 10. Generate AI response
if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("LearnMate AI is thinking..."):

            try:
                prompt = f"""
                You are LearnMate AI, a friendly educational tutor.

                Explain concepts in simple English.
                Give examples wherever necessary.
                Break difficult topics into easy steps.
                Make explanations suitable for students.

                Student question: {question}
                """

                response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

                answer = response.text

                if not answer:
                    answer = "Sorry, I could not generate an answer."

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Error: {e}")
