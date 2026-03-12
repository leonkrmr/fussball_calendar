import json
from base_api import request_api, CLUB_ID

# update latest responses
def get_club():
    res = request_api("club/" + CLUB_ID)
    with open('last_responses/club.json', 'w', encoding='utf-8') as f:
        json.dump(res.json(), f, ensure_ascii=False, indent=4)


def get_club_info():
    res = request_api("/club/info/" + CLUB_ID)
    with open("last_responses/club_info.json", "w", encoding='utf-8') as f:
        json.dump(res.json(), f, ensure_ascii=False, indent=4)
