# Business Coach Agent

An AI-powered business coach that uses Claude with real-time web search to deliver advice grounded in current market conditions, recent industry news, and up-to-date competitive intelligence.

## Features

- **Real-time market intelligence** — searches the web during conversations to pull current data
- **Adaptive thinking** — uses Claude's extended reasoning for complex strategic questions
- **Multi-turn memory** — maintains full conversation context throughout the session
- **Streaming output** — responses appear in real-time as Claude generates them
- **Expert coaching persona** — covers strategy, fundraising, GTM, operations, and leadership

## Setup

1. Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

2. Copy the environment template and add your API key:

```bash
cp .env.example .env
```

Edit `.env` and set `ANTHROPIC_API_KEY` to your key from [console.anthropic.com](https://console.anthropic.com).

## Usage

```bash
python business_coach_agent.py
```

Type your business question or challenge at the prompt. The agent will search for current market data as needed and coach you through your situation. Type `quit` to end the session.

## Example Topics

- "We're trying to find product-market fit in the B2B SaaS space — what's working right now?"
- "I need to raise a Series A. What does the current funding environment look like?"
- "Our main competitor just raised $50M. How should we respond?"
- "Help me think through our pricing strategy given current market conditions."
- "What are the most common scaling mistakes founders make in our stage?"

## Tech Stack

- **Model**: Claude Opus 4.8 (`claude-opus-4-8`)
- **Tools**: `web_search_20260209`, `web_fetch_20260209`
- **SDK**: Anthropic Python SDK
