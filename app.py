import gradio as gr

from debate import run_debate, MAX_ROUNDS


def debate(country, rounds):
    if not country.strip():
        raise gr.Error("Please enter a country.")

    chat = []
    try:
        for round_number, name, text in run_debate(country, rounds):
            role = "user" if name == "Government" else "assistant"
            icon = "🏛️" if name == "Government" else "📢"
            chat.append({"role": role, "content": f"{icon} **{name} (Round {round_number})**\n\n{text}"})
            yield chat
    except Exception as error:
        raise gr.Error(str(error))


with gr.Blocks(title="LLM Political Debate") as demo:
    gr.Markdown("# 🗳️ Government vs. Opposition\nAn AI debate using World Bank statistics.")
    country = gr.Textbox(label="Country (user prompt)", placeholder="e.g. Egypt")
    rounds = gr.Slider(1, MAX_ROUNDS, value=2, step=1, label="Rounds")
    button = gr.Button("Start debate", variant="primary")
    chatbot = gr.Chatbot(label="Debate", height=500)

    button.click(debate, inputs=[country, rounds], outputs=chatbot)

if __name__ == "__main__":
    demo.launch()