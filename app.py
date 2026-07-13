import json
import requests
import streamlit as st


st.set_page_config(page_title="Local Chatbot", page_icon="🤖", layout="centered")

DEFAULT_OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen2.5-coder:7b"

st.markdown(
    """
    <style>
        .stApp {
            background: #f7f7f5;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 900px;
        }
        .hero {
            padding: 1.25rem 1.4rem;
            border: 1px solid #e4e4de;
            border-radius: 14px;
            background: #ffffff;
            box-shadow: 0 10px 28px rgba(17, 24, 39, 0.05);
            margin-bottom: 1rem;
        }
        .hero h1 {
            margin: 0;
            font-size: 2.1rem;
        }
        .hero p {
            margin: 0.45rem 0 0;
            color: #555555;
        }
        .chip-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-top: 1rem;
        }
        .chip {
            display: inline-block;
            padding: 0.4rem 0.7rem;
            border-radius: 999px;
            background: #f2f2ef;
            color: #4b5563;
            font-size: 0.88rem;
            border: 1px solid #e3e3dc;
        }

        @media (prefers-color-scheme: dark) {
            .stApp {
                background: #0f1115;
                color: #e5e7eb;
            }

            .hero {
                background: #161b22;
                border-color: #2a2f36;
                box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
            }

            .hero p {
                color: #cbd5e1;
            }

            .chip {
                background: #1f252d;
                color: #d1d5db;
                border-color: #2a2f36;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>🤖 Local Chatbot</h1>
        <p>A simple Streamlit interface for chatting with a local model through Ollama.</p>
        <div class="chip-row">
            <span class="chip">Streamlit</span>
            <span class="chip">Ollama</span>
            <span class="chip">Streaming chat</span>
            <span class="chip">Local</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Settings")
    ollama_url = st.text_input("Ollama URL", value=DEFAULT_OLLAMA_URL)
    model = st.text_input("Model", value=DEFAULT_MODEL)
    st.caption("Examples: `llama3.1`, `mistral`, `qwen2.5-coder:7b`.")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("Tips")
    st.write("- Ask for a short explanation.")
    st.write("- Try generating code.")
    st.write("- Use a model installed in Ollama.")


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


def stream_ollama_response(prompt: str, url: str, model: str):
    payload = {"model": model, "prompt": prompt, "stream": True}
    response = requests.post(url, json=payload, stream=True, timeout=300)
    response.raise_for_status()

    full_response = ""
    for line in response.iter_lines():
        if not line:
            continue
        chunk = json.loads(line.decode("utf-8"))
        full_response += chunk.get("response", "")
        yield full_response


user_input = st.chat_input("Type something...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        try:
            final_response = ""
            for partial_response in stream_ollama_response(user_input, ollama_url, model):
                final_response = partial_response
                response_placeholder.markdown(f"{partial_response}▌")

            response_placeholder.markdown(final_response)
            st.session_state.messages.append({"role": "assistant", "content": final_response})
        except requests.exceptions.ConnectionError:
            st.error("Error: Ollama is not responding. Start it locally and try again.")
        except requests.exceptions.HTTPError as error:
            st.error(f"HTTP error from Ollama: {error}")
        except json.JSONDecodeError:
            st.error("Received an invalid response from Ollama.")
