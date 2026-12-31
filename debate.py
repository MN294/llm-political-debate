import os
from dotenv import load_dotenv
from groq import Groq

from facts import get_facts
from prompts import GOVERNMENT, OPPOSITION, user_prompt

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"), max_retries=5)

SPEAKERS = [
    ("Government", "openai/gpt-oss-120b", GOVERNMENT),
    ("Opposition", "openai/gpt-oss-20b", OPPOSITION),
]
MAX_ROUNDS = 10


def ask(model, system, prompt):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        reasoning_effort="low",
        max_completion_tokens=1000,
    )
    text = response.choices[0].message.content
    if not text:
        raise RuntimeError(f"{model} returned an empty answer. Try again.")
    return text.strip()


def run_debate(country, rounds):
    rounds = max(1, min(int(rounds), MAX_ROUNDS))
    facts = get_facts(country)
    history = []

    for round_number in range(1, rounds + 1):
        for name, model, system in SPEAKERS:
            text = ask(model, system, user_prompt(country, facts, history))
            history.append(f"{name}: {text}")
            yield round_number, name, text


if __name__ == "__main__":
    for round_number, name, text in run_debate("Egypt", 2):
        print(f"\n--- Round {round_number}: {name} ---\n{text}")