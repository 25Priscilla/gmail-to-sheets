import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Gmail API scope
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/spreadsheets'
]


def get_gmail_service():
    print("Starting Gmail service...")
    creds = None

    # token.json stores the user's access and refresh tokens
    if os.path.exists('token.json'):
        print("Token found, using existing credentials")
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    else:
        print("No token found")

    # If there are no valid credentials, ask user to log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            print("Opening browser for Google login...")
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials/credentials.json', SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save credentials
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
            print("token.json created!")

    service = build('gmail', 'v1', credentials=creds)
    print("Gmail service ready!")
    return service


def get_unread_emails(service, max_results=20):
    print(f"Fetching up to {max_results} unread emails...")
    results = service.users().messages().list(
        userId='me',
        labelIds=['INBOX', 'UNREAD'],
        maxResults=max_results
    ).execute()

    messages = results.get('messages', [])
    print(f"Found {len(messages)} unread emails")
    return messages


def mark_as_read(service, msg_id):
    print(f"Marking message {msg_id} as read")
    service.users().messages().modify(
        userId='me',
        id=msg_id,
        body={'removeLabelIds': ['UNREAD']}
    ).execute()


# ---------------- MAIN SCRIPT ----------------
if __name__ == "__main__":
    service = get_gmail_service()
    unread_emails = get_unread_emails(service, max_results=20)

    for msg in unread_emails:
        mark_as_read(service, msg['id'])

    print("Unread email processing completed!")
