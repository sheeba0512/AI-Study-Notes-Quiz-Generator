import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Page settings
st.set_page_config(
    page_title="AI Study Notes & Quiz Generator",
    page_icon="📚"
)

st.title("📚 AI Study Notes & Quiz Generator")
st.write("Enter a topic and let AI prepare your study notes and quiz!")

# Topic input
topic = st.text_input("Enter your study topic")

if st.button("Generate Study Notes and Quiz"):

    if not topic.strip():
        st.warning("Please enter a topic first.")

    elif not api_key:
        st.error("API key not found. Please check your .env file.")

    else:
        try:
            client = Groq(api_key=api_key)

            with st.spinner("AI is preparing your notes and quiz..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a helpful study assistant. "
                                "Create simple, accurate study notes and "
                                "exactly five multiple-choice questions. "
                                "Give four options for each question and "
                                "an answer key at the end."
                            )
                        },
                        {
                            "role": "user",
                            "content": f"""
                            Topic: {topic}

                            Create:
                            1. Short and easy-to-understand study notes.
                            2. Exactly 5 multiple-choice questions.
                            3. Four options (A, B, C, D) for each question.
                            4. Correct answer key at the end.
                            """
                        }
                    ],
                    temperature=0.5
                )

            result = response.choices[0].message.content

            st.success("Your study material is ready!")

            st.subheader("📖 Study Notes and Quiz")
            st.markdown(result)

        except Exception as e:
            st.error("Something went wrong. Please check your internet, API key, or model access.")
            st.caption(str(e))