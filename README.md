# Local Chatbot with Ollama

A minimal but polished web interface for chatting with a local model through [Ollama](https://ollama.com/) using [Streamlit](https://streamlit.io/).

## Features

- Real-time chat with streaming responses.
- Simple Ollama URL and model configuration from the sidebar.
- Chat history kept in the current session.
- Clean UI ready for GitHub.

## Libraries

- `streamlit` for the web interface.
- `requests` for calling the Ollama API.
- `json` from the Python standard library for reading the stream.

## Requirements

- Python 3.10 or newer.
- Ollama installed and running locally.
- A model pulled into Ollama, for example `qwen2.5-coder:7b` or `llama3.1`.

## How to run it

1. Install Ollama from the official website and start it on your machine.
2. Pull a model, for example:

```bash
ollama pull qwen2.5-coder:7b
```

3. Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

4. Start the app:

```bash
streamlit run app.py
```

5. Open the browser at the address shown by Streamlit, usually `http://localhost:8501`.

## Configuration

In `app.py` you can change the default values:

- `DEFAULT_OLLAMA_URL` if Ollama is running on a different address.
- `DEFAULT_MODEL` if you want to use a different model.

Alternatively, you can use the fields in the app sidebar without touching the code.

## Project structure

- `app.py` contains the full Streamlit interface.
- `requirements.txt` lists the Python dependencies.
