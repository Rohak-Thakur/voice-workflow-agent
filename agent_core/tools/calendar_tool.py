import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from utils.logger import logger

def get_calendar_service(scopes):
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", scopes)
    if not creds or not creds.valid:
        raise RuntimeError("No valid Google credentials found — run OAuth flow per README")
    service = build('calendar', 'v3', credentials=creds)
    return service

def create_event(summary: str, start_iso: str, end_iso: str, attendees_emails: list=[]):
    service = get_calendar_service(["https://www.googleapis.com/auth/calendar.events"])

    event = {
        'summary': summary,
        'start': {
            'dateTime': start_iso,
            'timeZone': "Asia/Kolkata"
        },
        'end': {
            'dateTime': end_iso,
            'timeZone': "Asia/Kolkata"
        },
        'attendees': [{'email': e} for e in attendees_emails]
    }

    created = service.events().insert(
        calendarId='primary',
        body=event,
        sendUpdates='all'
    ).execute()

    logger.info(f"Created calendar event {created.get('id')}")
    return created

