from lookup import lookup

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

from lookup import client

def ask(question: str) -> str:
    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config={"tools": [lookup_tool]},
    )
    return reply.text
