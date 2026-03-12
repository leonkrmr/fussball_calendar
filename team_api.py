from base_api import request_api, format_folder_name
import json

def get_team_next_games(team_name, team_id):
    res = request_api("/team/next_games/" + team_id).json()
    res["team_name"] = team_name
    team_name = format_folder_name(team_name)
    with open("last_responses/team_games/" + team_name + ".json", "w", encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=4)

def filter_team_info():
    with open("last_responses/club.json", "r", encoding='utf-8') as f:
        club_teams = json.load(f)
        teams = []
        for club in club_teams["data"]:
            teams.append({"name": club["name"], "id": club["id"]})
        with open("short_info/club_teams.json", "w", encoding='utf-8') as f:
            json.dump(teams, f, ensure_ascii=False, indent=4)

def get_all_team_next_games():
    with open("short_info/club_teams.json", "r", encoding='utf-8') as f:
        for club in json.load(f):
            get_team_next_games(club["name"], club["id"])
