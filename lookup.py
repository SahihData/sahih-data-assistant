import json
import pandas as pd
from google.genai import types
from search import client

df = pd.read_csv("data/budget_panel.csv")

ITEMS = {"development": "development spending", "current_total": "current spending", "total": "total spending"}

PROMPT = """Read this question about Pakistan's provincial budgets.
If it asks for one figure, return JSON with these keys:
"province": one of "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan" (KP means Khyber Pakhtunkhwa)
"year": the year as a number. "2019", "FY2019" and "2018-19" all mean 2019.
"item": "development", "current_total" or "total". Use "total" if the question doesn't say.
If it doesn't ask for one figure, return {{"province": null}}.
Question: {question}"""

def parse(question):
    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=PROMPT.format(question=question),
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(reply.text)

def money(x):
    return "not available" if pd.isna(x) else f"Rs {x / 1000:,.1f} billion"

def source(x):
    return "" if pd.isna(x) else f" ({x})"

def lookup(p):
    if not p.get("year"):
        return "Which year? The data covers FY2017 to FY2026."
    item = p.get("item") if p.get("item") in ITEMS else "total"
    year = int(p["year"])
    fy = f"FY{year}"
    rows = df[(df.province == p["province"]) & (df.fiscal_year == fy) & (df.item == item)]
    if rows.empty:
        return f"I don't have {p['province']} {fy} in the data, which covers FY2017 to FY2026."
    r = rows.iloc[0]
    lines = [
        f"**{r.province}, {ITEMS[r['item']]}, {fy} (July {year - 1} to June {year})**",
        f"- Budget: {money(r.budget_estimate)}{source(r.budget_source)}",
        f"- Revised: {money(r.revised_estimate)}{source(r.revised_source)}",
        f"- Actual, province's own accounts: {money(r.actual_province)}{source(r.actual_province_source)}",
        f"- Actual, Finance Division: {money(r.actual_finance_division)}{source(r.actual_fd_source)}",
    ]
    if not pd.isna(r["flags"]):
        lines.append(f"- Notes: {r['flags']}")
    return "\n".join(lines)
