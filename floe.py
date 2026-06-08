from langgraph.graph import StateGraph, END
from typing import TypedDict
import requests, os
from dotenv import load_dotenv

load_dotenv()
FLOE_API_KEY = os.environ["FLOE_API_KEY"]

class AgentState(TypedDict):
    url: str
    title: str
    cost: str
    summary: str

def fetch_via_floe(state: AgentState):
    response = requests.post(
        "https://credit-api.floelabs.xyz/v1/proxy/fetch",
        headers={"Authorization": f"Bearer {FLOE_API_KEY}",
                "Content-Type": "application/json"},
        json={
            "url": "https://api.exa.ai/contents",
            "method": "POST",
            "headers": {"Content-Type": "application/json"},
                "body": f'{{"urls":["{state["url"]}"],"text":true}}'
            }
        )
    data = response.json()
    if "error" in data:
        raise RuntimeError(f"Floe API error: {data['error']} (available: {data.get('available', '?')}, required: {data.get('required', '?')})")
    return {
        "title": data["results"][0]["title"],
        "cost": str(data["costDollars"]["total"]),
            "summary": data["results"][0].get("text", "")[:300]
        }

    def report(state: AgentState):
        print(f"\nAgent Report")
        print(f"URL:     {state['url']}")
        print(f"Title:   {state['title']}")
        print(f"Cost:    ${state['cost']}")
        print(f"Preview: {state['summary'][:150]}...")
        return {}

    graph = StateGraph(AgentState)
    graph.add_node("fetch", fetch_via_floe)
    graph.add_node("report", report)
    graph.set_entry_point("fetch")
    graph.add_edge("fetch", "report")
    graph.add_edge("report", END)

    app = graph.compile()
    app.invoke({"url": "https://www.floelabs.xyz", "title": "", "cost": "", "summary": ""})