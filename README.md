# GROQ LangChain Example

A minimal FastAPI server demonstrating how to use Groq's ChatGroq model together with LangChain-style prompts. This repository includes `serve.py`, which wires a prompt template to the `ChatGroq` model and exposes the chain via a HTTP endpoint.

## Features

- Example ChatGroq model usage with a ChatPromptTemplate
- FastAPI-based server with a single chain endpoint (`/chain`)
- Simple environment-based configuration using a `.env` file

## Requirements

- Python 3.9+
- A valid GROQ API key (set in `GROQ_API_KEY` environment variable)

Python packages used (install via pip):

- fastapi
- uvicorn
- python-dotenv
- langchain_core
- langchain_groq
- langserve
- requests (optional, for example client)

You can install the common packages with:

```bash
pip install fastapi uvicorn python-dotenv langchain_core langchain_groq langserve requests
```

Or add a `requirements.txt` and install via `pip install -r requirements.txt`.

## Environment

Create a `.env` file in the repository root or set environment variables directly. Example `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Running the server

Start the server with:

```bash
python serve.py
```

or using uvicorn directly:

```bash
uvicorn serve:app --host 127.0.0.1 --port 8000
```

By default the example binds to `127.0.0.1:8000`.

## API

The server exposes a POST endpoint at `/chain` (added by `langserve.add_routes`). The chain in `serve.py` expects two inputs: `language` and `text`, because the prompt template is:

- system: "Give a response in {language} to the user input."
- user: "{text}"

Example request (curl):

```bash
curl -X POST "http://127.0.0.1:8000/chain" \
  -H "Content-Type: application/json" \
  -d '{"language":"English","text":"Hello, how are you?"}'
```

Example Python client using requests:

```python
import requests

url = "http://127.0.0.1:8000/chain"
payload = {"language": "English", "text": "Tell me a short poem about winter."}
resp = requests.post(url, json=payload)
print(resp.status_code, resp.text)
```

The response body is the string produced by the chain (the output parser in the example uses `StrOutputParser`).

## serve.py notes

- The example initializes `ChatGroq` with `model="groq/compound-mini"` and the `GROQ_API_KEY` from the environment.
- The chain is composed as: `ChatPromptTemplate -> ChatGroq -> StrOutputParser`.
- Routes are added via `langserve.add_routes(app, chain, path="/chain")`.

## Troubleshooting

- 401 / authentication errors: verify `GROQ_API_KEY` is set and valid.
- Dependency errors: ensure packages are installed in the active environment.
- If the endpoint schema does not match your client, inspect the chain inputs and adjust the JSON keys accordingly (`language`, `text`).

## Contributing

Contributions, bug reports, and improvements are welcome. Please open issues or pull requests with clear descriptions.

## License

MIT License — feel free to reuse and adapt.
