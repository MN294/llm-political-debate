# LLM Political Debate

Two LLMs debate the politics of a chosen country: one represents the government, the other the opposition.

## Features
- Government: `openai/gpt-oss-120b`. Opposition: `openai/gpt-oss-20b` (free tier on Groq)
- Statistics fetched from the World Bank API and shared by both sides
- Country specified in the user prompt
- Up to 10 rounds, with a Gradio interface

## Setup
```bash
python -m venv venv
venv\Scripts\activate      # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:
```
GROQ_API_KEY=your_key_here
```

Run `python app.py` and open http://127.0.0.1:7860

## Screenshot
![Debate](llmscreenshot.png)

## Limitations
The models are told to use only the supplied statistics, but their arguments can still be wrong. Free-tier rate limits may slow or stop long debates.