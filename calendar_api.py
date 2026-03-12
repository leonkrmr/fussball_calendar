import datetime
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar.events']


def __get_calendar_service__():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('calendar', 'v3', credentials=creds)


def create_event(summary: str, location: str, description: str, start_date_time: str, end_date_time: str) -> None:
    """

    :param summary: str
    :param location: str
    :param description: str
    :param start_date_time: str - format YYYY-MM-DDTHH:MM:SS
    :param end_date_time: str - format YYYY-MM-DDTHH:MM:SS
    """
    service = __get_calendar_service__()

    event = {
        'summary': summary,
        'location': location,
        'description': description,
        'start': {
            'dateTime': start_date_time,
            'timeZone': 'Europe/Berlin',
        },
        'end': {
            'dateTime': end_date_time,
            'timeZone': 'Europe/Berlin',
        },
        'reminders': {
            "useDefault": False,
        }
    }

    event_result = service.events().insert(calendarId='primary', body=event).execute()

    print(f"Event erstellt: {summary}, {datetime.datetime.fromisoformat(start_date_time).strftime("%d/%m/%Y, %H:%M:%S")} {event_result.get('htmlLink')}")

