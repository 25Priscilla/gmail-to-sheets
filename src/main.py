from gmail_service import get_gmail_service, get_unread_emails, mark_as_read
from email_parser import parse_email
from sheets_service import get_sheets_service, append_to_sheet

# 🔴 PASTE YOUR SPREADSHEET ID HERE
SPREADSHEET_ID = '1xlq4f0-xtrbDy2z4J1sppDS_zIjiLdpmUkeoAnU8r3o'


def main():
    gmail_service = get_gmail_service()
    sheets_service = get_sheets_service()

    unread_emails = get_unread_emails(gmail_service)

    if not unread_emails:
        print("No new unread emails found.")
        return

    print(f"Found {len(unread_emails)} unread emails.")

    for msg in unread_emails:
        email_data = parse_email(gmail_service, msg['id'])

        append_to_sheet(
            sheets_service,
            SPREADSHEET_ID,
            email_data
        )

        mark_as_read(gmail_service, msg['id'])

        print(f"Saved email from: {email_data['from']}")

    print("All emails saved to Google Sheets ✔")


if __name__ == "__main__":
    main()
