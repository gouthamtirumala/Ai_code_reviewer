from google import genai
from google.genai import types
import streamlit as st


# Streamlit UI
st.title('AI Code Review')


# user input
user_prompt=st.text_area('Enter your code')
# process ai review

if st.button("code Review"):
    if user_prompt.strip():
# System Instruction for AI Model
        system_prompt = """
    Given a Python, C, C++, SQL, or Java code snippet, analyze the submitted code and identify bugs, errors, or areas of improvement.
    Provide the fixed code and explain the reasoning behind the corrections or suggestions.
    """

# Reads GEMINI_API_KEY from the environment
        client = genai.Client()
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_prompt,
            config=types.GenerateContentConfig(system_instruction=system_prompt),
        )

        st.subheader("AI Review")
        st.write(response.text)
    else:
        st.warning("please enter some code to review")


