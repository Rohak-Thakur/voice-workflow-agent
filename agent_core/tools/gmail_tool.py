import base64
from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from utils.config import GOOGLE_OAUTH_CRED_FILE, GOOGLE_TOKEN_FILE
from utils.logger import logger

def get_gmail_service(scopes):
    creds = None
    if GOOGLE_TOKEN_FILE and os.path.exists(GOOGLE_TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(GOOGLE_TOKEN_FILE, scopes)
    # If no valid credentials, raise; in prototype run the oauth flow separately (README has steps)
    if not creds or not creds.valid:
        raise RuntimeError("No valid Google credentials found — run the OAuth flow per README")
    service = build('gmail', 'v1', credentials=creds)
    return service

def send_email(to: str, subject: str, body: str) -> dict:
    service = get_gmail_service(["https://www.googleapis.com/auth/gmail.send"])
    message = MIMEText(body)
    message['to'] = to
    message['subject'] = subject
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    send_req = {'raw': raw}
    result = service.users().messages().send(userId='me', body=send_req).execute()
    logger.info(f"Sent email to {to}")
    return result
