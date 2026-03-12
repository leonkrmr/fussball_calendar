from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
import requests

load_dotenv()

API_TOKEN = os.getenv("API_KEY")
CLUB_ID = os.getenv("CLUB_ID")
BASE_URL = "https://api-fussball.de/api"

def request_api(path, params=None):
    return requests.get(BASE_URL + path, params=params, headers={"x-auth-token": API_TOKEN})

REPLACEMENTS = {
    "ö": "oe",
    "ä": "ae",
    "ü": "ue",
    "/": "_",
    "​": "",
    " ": "_",
    "-": "_"
}

def format_folder_name(name: str):
    name = name.lower()
    for old, new in REPLACEMENTS.items():
        name = name.replace(old, new)
    marked = []
    for ind, c in enumerate(name):
        if not ind + 1 > len(name) - 1:
            if c == "_" and name[ind + 1] == "_":
                marked.append(ind)
    for mark in marked:
        name = name[:mark] + name[mark + 1:]
    return name


# YYYY-MM-DDTHH:MM:SS
def date_time_to_iso(date, time):
    combine_date = f"{date} {time}"
    dt_obj = datetime.strptime(combine_date, "%d.%m.%Y %H:%M")
    return dt_obj.isoformat()

def add_time_to_iso(iso, hours):
    dt_obj = datetime.fromisoformat(iso) + timedelta(hours=hours)
    return dt_obj.isoformat()