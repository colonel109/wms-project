
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = [
    "https://www.googleapis.com/auth/drive.file"
]

def connect_drive(credential, token):
    creds = None

    if token.exists():
        creds = Credentials.from_authorized_user_file(
            token,
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                credential,
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        token.write_text(
            creds.to_json(),
            encoding="utf-8"
        )

    service = build(
        "drive",
        "v3",
        credentials=creds
    )

    return service
