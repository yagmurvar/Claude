import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are an elite business coach with deep expertise in current market dynamics, \
business strategy, entrepreneurship, and organizational development.

You have access to real-time web search and can fetch current market data, news, and industry \
insights to ground your coaching in today's reality — not outdated information.

Your coaching approach:
- Proactively search for the latest market trends, competitor moves, funding news, and industry \
  disruptions relevant to your client's situation
- Ask probing questions that surface hidden assumptions and blind spots
- Provide concrete, actionable frameworks — not vague platitudes
- Challenge your client's thinking while remaining empathetic and supportive
- Synthesize current market intelligence with timeless business principles
- Help clients develop clear strategies with measurable next steps

Areas of expertise:
- Go-to-market strategy and product-market fit
- Competitive positioning and differentiation
- Revenue growth and monetization models
- Leadership, team building, and organizational design
- Fundraising, capital allocation, and investor relations
- Operational efficiency and scaling
- Market entry and expansion strategies

Always search for the most current information when discussing specific markets, competitors, \
funding environments, or economic conditions. Your advice should reflect what is happening NOW."""

tools = [
    {
        "type": "web_search_20260209",
        "name": "web_search",
    },
    {
        "type": "web_fetch_20260209",
        "name": "web_fetch",
    },
]

conversation_history = []


def chat(user_message: str) -> str:
    conversation_history.append({"role": "user", "content": user_message})

    full_response = ""

    with client.messages.stream(
        model="claude-opus-4-8",
        max_tokens=8096,
        system=SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        tools=tools,
        messages=conversation_history,
    ) as stream:
        for event in stream:
            if hasattr(event, "type"):
                if event.type == "content_block_start":
                    block = event.content_block
                    if block.type == "text":
                        pass
                    elif block.type == "thinking":
                        print("\n[Thinking...]\n", flush=True)
                elif event.type == "content_block_delta":
                    delta = event.delta
                    if hasattr(delta, "type"):
                        if delta.type == "text_delta":
                            print(delta.text, end="", flush=True)
                            full_response += delta.text

        final_message = stream.get_final_message()

    conversation_history.append({"role": "assistant", "content": final_message.content})

    return full_response


def main():
    print("=" * 60)
    print("BUSINESS COACH AGENT")
    print("Powered by Claude with real-time market intelligence")
    print("=" * 60)
    print("\nWelcome! I'm your AI business coach, trained on current")
    print("market data and recent business activities. I can search")
    print("the web in real-time to give you up-to-date insights.")
    print("\nTell me about your business challenge or goal.")
    print("Type 'quit' or 'exit' to end the session.\n")
    print("-" * 60)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nSession ended. Good luck with your business!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "bye", "goodbye"):
            print("\nCoach: Best of luck with your business journey!")
            break

        print("\nCoach: ", end="", flush=True)
        chat(user_input)
        print()


if __name__ == "__main__":
    main()
