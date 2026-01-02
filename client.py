import requests
import streamlit as st

# Function to call LangServe API
def get_groq_response(input_text):
    json_body = {
        "input": {
            "language": "French",
            "text": input_text
        },
        "config": {},   # optional, can be empty
        "kwargs": {}    # optional, can be empty
    }

    response = requests.post(
        "http://127.0.0.1:8000/chain/invoke",
        json=json_body
    )

    # Return the output from the response
    return response.json()

# Streamlit UI
st.title("LLM Application Using LCEL")

input_text = st.text_input("Enter the text you want to convert to French")

if input_text:
    result = get_groq_response(input_text)
    st.success(result.get("output", "No output returned"))