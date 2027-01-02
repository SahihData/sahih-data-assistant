from lookup import lookup

def lookup_tool(province: str, year: int, item: str) -> str:
    """Look up one budget figure for a Pakistani province.
    province: Punjab, Sindh, Khyber Pakhtunkhwa or Balochistan.
    year: fiscal year as a number, e.g. 2019 means July 2018 to June 2019.
    item: one of current, development or total."""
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
