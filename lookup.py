import json
import pandas as pd
from google.genai import types
from search import client

df = pd.read_csv("data/budget_panel.csv")

ITEMS = {"development": "development spending", "current_total": "current spending", "total": "total spending"}

PROMPT = """Read this question about Pakistan's provincial budgets.
Return JSON with these keys:
"type": "single" if it asks for one province's figure, "rank" if it compares or ranks the provinces (most, least, highest, lowest, compare, which province), or null for anything else.
"province": one of "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan" (KP means Khyber Pakhtunkhwa), or null for "rank".
"year": the year as a number. "2019", "FY2019" and "2018-19" all mean 2019.
"item": "development", "current_total" or "total". Use "total" only if the question names no kind of spending. If it names something else, like education or health, write that word as it is.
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
    item = p.get("item") or "total"
    if item not in ITEMS:
        return f"I don't have '{item}' in this data. I can give current, development or total spending."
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
def actual_used(r):
    """Province's own actual; Finance Division figure only where that's missing."""
    if not pd.isna(r.actual_province):
        return r.actual_province, "province's own accounts"
    if not pd.isna(r.actual_finance_division):
        return r.actual_finance_division, "Finance Division (province's own actual missing)"
    return None, None

def rank(p):
    if not p.get("year"):
        return "Which year? The data covers FY2017 to FY2026."
    item = p.get("item") or "total"
    if item not in ITEMS:
        return f"I don't have '{item}' in this data. I can give current, development or total spending."
    year = int(p["year"])
    fy = f"FY{year}"
    rows = df[(df.fiscal_year == fy) & (df.item == item)]
    found, missing = [], []
    for _, r in rows.iterrows():
        value, used = actual_used(r)
        if value is None:
            missing.append(r.province)
        else:
            found.append((value, r.province, used))
    if not found:
        return f"No actual figures for {fy} in the data."
    found.sort(reverse=True)
    lines = [f"**Provinces ranked by actual {ITEMS[item]}, {fy} (July {year - 1} to June {year})**"]
    for i, (value, province, used) in enumerate(found, 1):
        lines.append(f"{i}. {province}: {money(value)} ({used})")
    if missing:
        lines.append(f"No actual figure for: {', '.join(missing)}.")
    return "\n".join(lines)
