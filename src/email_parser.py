import base64
from bs4 import BeautifulSoup

MAX_CONTENT_LENGTH = 2000


def get_header(headers, name):
    for header in headers:
        if header['name'].lower() == name.lower():
            return header['value']
    return ""


def decode(data):
    return base64.urlsafe_b64decode(data).decode('utf-8', errors='ignore')


def extract_text(payload):
    texts = []

    # If this part has data
    body = payload.get('body', {})
    data = body.get('data')
    mime = payload.get('mimeType')

    if data:
        decoded = decode(data)
        if mime == 'text/plain':
            texts.append(decoded)
        elif mime == 'text/html':
            soup = BeautifulSoup(decoded, 'html.parser')
            texts.append(soup.get_text(separator="\n"))

    # If this part has sub-parts, recurse
    for part in payload.get('parts', []):
        texts.extend(extract_text(part))

    return texts


def get_email_body(payload):
    texts = extract_text(payload)

    # Prefer plain text over HTML
    body = "\n".join(texts).strip()

    if len(body) > MAX_CONTENT_LENGTH:
        body = body[:MAX_CONTENT_LENGTH] + "\n\n[Content truncated]"

    return body


def parse_email(service, msg_id):
    message = service.users().messages().get(
        userId='me',
        id=msg_id,
        format='full'
    ).execute()

    headers = message['payload']['headers']
    payload = message['payload']

    return {
        'from': get_header(headers, 'From'),
        'subject': get_header(headers, 'Subject'),
        'date': get_header(headers, 'Date'),
        'content': get_email_body(payload)
    }
