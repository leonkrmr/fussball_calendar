import json
import os
from calendar_api import create_event
from base_api import date_time_to_iso, add_time_to_iso

def register_all_next_games():
    files = [f for f in os.listdir("last_responses/team_games") if f.endswith(".json")]
    for file in files:
        with open(f"last_responses/team_games/{file}") as f:
            data = json.load(f)
            team_name = data["team_name"]
            games = data["data"]
            for game in games:
                start_date = date_time_to_iso(game["date"], game["time"])
                end_date = add_time_to_iso(start_date, 2)
                create_event(
                    summary=game["homeTeam"] + " - " + game["awayTeam"],
                    description=team_name,
                    location="",
                    start_date_time=start_date,
                    end_date_time=end_date,
                )

register_all_next_games()