from lookup import lookup

def lookup_tool(province: str, year: int, item: str) -> str:
    """Look up one budget figure for a Pakistani province.
    province: Punjab, Sindh, Khyber Pakhtunkhwa or Balochistan.
    year: fiscal year as a number, e.g. 2019 means July 2018 to June 2019.
    item: the spending line, e.g. education or development."""
    p = {"province": province, "year": year, "item": item}
    return str(lookup(p))
