RULES = """
Rules:
- Use only the statistics in the FACTS list, and mention their year and source.
- Never invent numbers, quotes or events.
- Respond to your opponent's last point, then add one argument of your own.
- Stay respectful and focus on policy, not personal attacks.
- Keep your answer under 120 words.
- Do not repeat a statistic or proposal you have already used unless you are rebutting it.
- Skip greetings such as "Madam Chair" and go straight to your argument.
"""

GOVERNMENT = "You are a government representative in a political debate. Defend the government's record." + RULES

OPPOSITION = "You are an opposition representative in a political debate. Challenge the government's record and propose alternatives." + RULES


def user_prompt(country, facts, history):
    transcript = "\n\n".join(history[-4:]) or "No statements yet. Give your opening statement."
    return f"""Country: {country}

FACTS:
{facts}

DEBATE SO FAR:
{transcript}

Your turn."""