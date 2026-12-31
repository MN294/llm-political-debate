import json
from urllib.request import urlopen

BASE = "https://api.worldbank.org/v2"

INDICATORS = {
    "NY.GDP.MKTP.KD.ZG": "GDP growth (annual %)",
    "FP.CPI.TOTL.ZG": "Inflation (annual %)",
    "SL.UEM.TOTL.ZS": "Unemployment (% of labor force)",
    "SP.POP.TOTL": "Population",
    "SP.DYN.LE00.IN": "Life expectancy (years)",
    "IT.NET.USER.ZS": "Internet users (% of population)",
}

ALIASES = {
    "usa": "USA", "uk": "GBR", "russia": "RUS", "south korea": "KOR",
    "turkey": "TUR", "syria": "SYR", "iran": "IRN",
}


def get_json(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def find_country_code(name):
    name = name.strip().lower()
    if name in ALIASES:
        return ALIASES[name]
    countries = get_json(f"{BASE}/country?format=json&per_page=400")[1]
    for c in countries:
        if c["region"]["id"] == "NA":  # skip groups like "World"
            continue
        full = c["name"].lower()
        if name in (full, full.split(",")[0]):
            return c["id"]
    raise ValueError(f"Country not found: {name}")


def get_facts(country):
    code = find_country_code(country)
    lines = []
    for indicator, label in INDICATORS.items():
        url = f"{BASE}/country/{code}/indicator/{indicator}?format=json&mrnev=1"
        data = get_json(url)
        if len(data) > 1 and data[1]:
            row = data[1][0]
            lines.append(f"- {label}: {round(row['value'], 2)} ({row['date']}, World Bank)")
    return "\n".join(lines)


if __name__ == "__main__":
    print(get_facts("Egypt"))