# AI API Integration Assignment

This project contains Python scripts to integrate and interact with multiple AI APIs including:
- OpenAI
- Groq
- Ollama (Local)
- Hugging Face
- Google Gemini
- Cohere

## Prerequisites
1. **Python 3.8+** installed on your system.
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy the `.env.example` file and rename it to `.env`:
   ```bash
   cp .env.example .env
   ```
4. Fill in your API keys in the newly created `.env` file. (Note: Ollama runs locally and does not require an API key by default).

## How to Run
Execute any of the Python files to interact with that specific AI provider. For example:
```bash
python openai_integration.py
```
Each script will:
- Prompt you for an input/query.
- Send the query securely to the AI provider.
- Display the response to the terminal.
- Catch and display errors if the API key is invalid or there is a network issue.

## Note on Ollama
Ollama requires you to have the Ollama service running locally on your machine. You can download it from [ollama.com](https://ollama.com/) and run a model (e.g., `ollama run llama3`) before successfully executing `ollama_integration.py`.
