import streamlit as st
import asyncio
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize the OpenAI client
client = AsyncOpenAI(
    base_url=os.getenv("OPENAI_API_BASE"),
    api_key="ollama",  # required but not used by Ollama
)

async def get_llm_response(prompt):
    try:
        stream = await client.chat.completions.create(
            model=os.getenv("MODEL_NAME"),
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            stream=True,
        )
        async for chunk in stream:
            yield chunk.choices[0].delta.content or ""
    except Exception as e:
        yield f"An error occurred: {e}"

def chat_interface():
    st.header("Chat with the LLM")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("What is up?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = st.write_stream(get_llm_response(prompt))
        st.session_state.messages.append({"role": "assistant", "content": response})