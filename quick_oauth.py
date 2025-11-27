# quick_oauth.py
from google_auth_oauthlib.flow import InstalledAppFlow
from utils.config import GMAIL_SCOPES, CALENDAR_SCOPES

SCOPES = list(set(GMAIL_SCOPES + CALENDAR_SCOPES))
flow = InstalledAppFlow.from_client_secrets_file('credentials/credentials.json', SCOPES)
creds = flow.run_local_server(port=0)
with open('token.json', 'w') as f:
    f.write(creds.to_json())
print("token.json saved")
