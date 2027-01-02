from lookup import lookup, rank
from answer import answer

ITEMS = {"current_total", "development", "total"}

def lookup_tool(province: str, year: int, item: str) -> str:
    """Look up one budget figure for a Pakistani province.
    province: Punjab, Sindh, Khyber Pakhtunkhwa or Balochistan.
    year: fiscal year as a number, e.g. 2019 means July 2018 to June 2019.
    item: one of current_total, development or total."""
    
    item = item.lower().strip()
    if item not in ITEMS:
        return f"Not found: this dataset has no '{item}' line. Available items: current, development, total."
    p = {"province": province, "year": year, "item": item}
    return str(lookup(p))

def rank_tool(year: int, item: str) -> str:
    """Rank all four provinces by actual spending for one year, highest first.
    Use this when the question compares provinces or asks which spent the most or least.
    year: fiscal year as a number, e.g. 2019 means July 2018 to June 2019.
    item: one of current_total, development or total."""
    item = item.lower().strip()
    if item not in ITEMS:
        return f"Not found: this dataset has no '{item}' line. Available items: current_total, development, total."
    return str(rank({"year": year, "item": item}))

def search_docs(question: str) -> str:
    """Search the dataset's documentation: sources, definitions, methods and known gaps.
    Use this for questions about what the data means or where it comes from, not for figures.
    question: the user's question in plain words."""
    text, hits = answer(question)
    sources = "; ".join(f"{c['source']} | {c['heading']}" for score, c in hits)
    return f"{text}\nSections used: {sources}"

from lookup import client

def ask(question: str) -> str:
    config = {
        "tools": [lookup_tool, rank_tool, search_docs],
        "system_instruction": "Answer only from the tool results. Keep every source and note the tools give. For any figure, use lookup_tool or rank_tool, never search_docs. If a figure question gives no year, ask which year.",    }
    for attempt in range(2):
        try:
            reply = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=question,
                config=config,
            )
            return reply.text
        except KeyError:
            continue
    return "Sorry, I couldn't answer that one. Try asking it a different way."