from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials

# ✅ COMBINED SCOPES (Gmail + Sheets)
SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/spreadsheets'
]


def get_sheets_service():
    creds = Credentials.from_authorized_user_file(
        'token.json', SCOPES
    )
    service = build('sheets', 'v4', credentials=creds)
    return service


def append_to_sheet(service, spreadsheet_id, row_data):
    sheet_range = 'Sheet1!A:D'

    values = [[
        row_data['from'],
        row_data['subject'],
        row_data['date'],
        row_data['content']
    ]]

    body = {
        'values': values
    }

    service.spreadsheets().values().append(
        spreadsheetId=spreadsheet_id,
        range=sheet_range,
        valueInputOption='RAW',
        insertDataOption='INSERT_ROWS',
        body=body
    ).execute()
