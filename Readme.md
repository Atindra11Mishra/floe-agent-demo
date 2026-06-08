# Floe Agent Demo

LangGraph agent that fetches web content through Floe's x402 payment proxy.

Built to explore Floe's developer experience as part of the Founding DevRel application.

## What it does

- Takes a URL as input
- Calls Floe's x402 proxy to fetch content via exa.ai
- Returns title, content preview, and cost paid
- Handles balance errors with clear error messages

## Stack

- Python + LangGraph
- Floe x402 proxy API
- exa.ai content API
- dotenv for config

## Run it

pip install -r requirements.txt
cp .env.example .env
# Add your FLOE_API_KEY to .env
python floe.py

## What I found dogfooding this

1. The proxy abstraction is clean — one HTTP request handles payment, signing, settlement
2. Cost breakdown in response body is clear (costDollars.total + by operation type)  
3. Balance error returns required: 1000 with no unit label — unclear if that's USDC microcents or dollars