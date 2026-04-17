# Restaurant Reservation Agent

AI-powered restaurant reservation system built from scratch using a local LLM. No LangChain or frameworks used.

## Features

- Search restaurants by cuisine, location, price range, or name
- Get personalized recommendations based on party size
- Check table availability for specific date and time
- Book reservations through natural conversation
- LLM determines intent — no hardcoded if-else logic

## Tech stack

- Qwen3:8b (local LLM via Ollama)
- Streamlit (frontend)
- Raw Python tool calling (no LangChain)

## Setup

1. Install Ollama from https://ollama.com

2. Pull the model:

    ollama pull qwen3:8b

3. Install Python dependencies:

    pip install -r requirements.txt

4. Generate the dataset:

    python generate.py

5. Run the app:
    
    streamlit run app.py

## Project structure

- `agent.py` — Agent loop with 4 tools and Ollama integration
- `app.py` — Streamlit chat UI
- `tools.py` — Tool definitions in JSON schema format
- `generate.py` — Restaurant dataset generator

## Example prompts

- "Find me an Italian restaurant in Adyar for 4 people"
- "Suggest a good restaurant for a date night"
- "Book Spice Italian for 2026-04-21 at 19:00, name is John"
