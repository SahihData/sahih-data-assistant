# Sahih Data assistant

Ask plain-English questions about Pakistan's provincial budgets and get answers with their sources.

**Live app:** https://sahih-data-assistant-wmjewyxdpabisczabfwfho.streamlit.app/

It works on two Sahih Data datasets: [provincial budget vs actual, FY2017-FY2026](https://github.com/SahihData/pakistan-provincial-budget-vs-actual) and the [Pakistan fiscal panel, FY2002-FY2026](https://github.com/SahihData/pakistan-fiscal-panel).

## What you can ask

- **A single figure:** "Sindh development spending in 2019" returns the budget, revised budget and both actuals, each with its source document and any notes.
- **A ranking:** "Which province spent most on development in 2020?" ranks the four provinces on each province's own actual, using the Finance Division figure only where that is missing, and says which one it used.
- **About the data:** "Why are there two actual figures?" answers from the datasets' documentation and cites the section it used.

A year like "2019" means fiscal year 2019, which runs from July 2018 to June 2019. The answer says so.

## How it works

The app first asks Gemini what kind of question it is, and sends it down one of two paths.

1. **Numbers (lookup.py).** Gemini only reads the question and picks out the province, year and item. Pandas then finds the row in the dataset's CSV. No AI touches the numbers: every figure comes straight from the CSV.
2. **Documents (RAG: chunks.py, search.py, answer.py).** The README and codebook files are split into sections at their headings, with long sections cut to about 150 words. Each section gets an embedding (gemini-embedding-001), cached in embeddings.json. A question is matched to the five closest sections, and Gemini answers from those alone, names the file for each fact, and says "I don't know" when the sections don't cover it.

## Files

| File | What it does |
|---|---|
| app.py | Streamlit page; routes each question to the numbers or the documents |
| lookup.py | Reads the question with Gemini, looks up single figures and rankings with pandas |
| chunks.py | Splits the documents into sections |
| search.py | Embeds the sections and finds the closest ones to a question |
| answer.py | Has Gemini answer from the matched sections, with citations |
| docs/ | The datasets' README and codebook files |
| data/budget_panel.csv | The budget vs actual panel |

## Run it yourself

1. Get a free Gemini API key and set it as `GEMINI_API_KEY`.
2. `pip install -r requirements.txt`
3. `streamlit run app.py`

If you change anything in docs/, the search index rebuilds itself on the next run, because search.py checks a fingerprint of the documents.

## Agent mode (Gemini tool calling)

Every question in the app is answered by a Gemini agent (`agent.py`). Gemini reads the question, chooses a tool, calls it, and answers only from what the tool returns, keeping every source. If a figure question gives no year, it asks for one.

**Tools**
- `lookup_tool(province, year, item)`: one province's budget, revised and actual figures for one fiscal year, with sources.
- `rank_tool(year, item)`: all four provinces ranked by actual spending for one fiscal year.
- `search_docs(question)`: searches the documentation for sources, definitions, methods and known gaps. Not used for figures.

Items are `current_total`, `development` or `total`. An item not in the data, such as education, returns "not found" instead of another figure.

**Examples**
- "How much did Punjab spend on development in 2019?" gives budget Rs 238.0 billion, revised Rs 227.9 billion, actual Rs 212.5 billion (province's own accounts) and Rs 242.5 billion (Finance Division).
- "Compare Punjab and Sindh development spending in 2019" calls the lookup tool once for each province.
- "Which province spent the most on development in 2020?" gives Punjab, Rs 233.5 billion (province's own accounts).
- "How much did Punjab spend on education in 2019?" says the data has no education line.

**Run it from the terminal**
python -c "from agent import ask; print(ask('Which province spent the most on development in 2020?'))"

## Limits

- Numbers cover the four provinces, FY2017-FY2026, for development, current and total spending.
- Rankings cover one year and one item at a time. Trends across years are not built yet.
- The bot can only explain what the documents say in words. If an answer says "I don't know", the documents don't cover it.
- Some figures were read by eye from scanned pages and are flagged in the data. Check the source before relying on a single figure.

## Built with

Python, pandas, Streamlit, Google Gemini (gemini-3.5-flash-lite, gemini-embedding-001), GitHub Codespaces and Streamlit Community Cloud.

Built by Faizan Ali as part of [Sahih Data](https://github.com/SahihData).
