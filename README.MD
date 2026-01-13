📧 Gmail to Google Sheets Automation (Python)
📌 Project Overview

This project automatically reads unread Gmail emails and logs their details into a Google Sheet using Python and Google APIs.
After storing the data, emails are marked as read to prevent duplicates.

1️⃣ High-Level Architecture Diagram
![Architecture Diagram](proof/architecture_diagram.jpeg)

2️⃣ Step-by-Step Setup Instructions

Create a Google Cloud Project
Enable:
Gmail API
Google Sheets API
Configure OAuth Consent Screen:
User Type: External

Scopes:
https://www.googleapis.com/auth/gmail.modify
https://www.googleapis.com/auth/spreadsheets


Create OAuth Client ID (Desktop App)
Download credentials.json and place it inside:
credentials/credentials.json

Install dependencies:
pip install -r requirements.txt

Create a Google Sheet with headers:
From | Subject | Date | Content

Add the Spreadsheet ID in the code

Run the project:
python main.py

3️⃣ Explanation
🔐 OAuth Flow Used
OAuth 2.0 Desktop Application flow
User authenticates via browser
Access and refresh tokens are stored in token.json
Subsequent runs reuse the token without re-authentication

🔄 Duplicate Prevention Logic
Only UNREAD emails are fetched
After saving to Google Sheets, emails are marked READ
Re-running the script does not duplicate entries

💾 State Persistence Method
Gmail’s read/unread state is used as persistence
OAuth session is stored in token.json
No external database is required

4️⃣ Challenge Faced & Solution
❗ Challenge
Some emails were received in HTML or multipart formats, causing HTML tags to appear in Google Sheets.
Additionally, long email bodies caused large row sizes.

✅ Solution
Implemented recursive email parsing
Converted HTML emails into clean plain text
Limited content length to fit Google Sheets cell constraints

5️⃣ Limitations
Email content is truncated to meet Google Sheets limits
Attachments are not processed
Only inbox emails are handled

📂 Proof of Execution

Screenshots included in the /proof/ folder:
Gmail inbox with unread emails
Google Sheet populated with data
OAuth consent screen

👩‍💻 Author
Priscilla Rachel Toby

✅ Conclusion
This project demonstrates:
Secure OAuth authentication
API integration
Automated data extraction
Duplicate prevention using Gmail state
It is suitable for automation tasks and internship evaluation.