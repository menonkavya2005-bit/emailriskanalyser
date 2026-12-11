
import imaplib
import email
import os
from email.header import decode_header

from analyser import analyze_email

IMAP_SERVER = "imap.gmail.com"
EMAIL_ADDRESS = "sussybaka67671115@gmail.com"

# Read the App Password from an environment variable
PASSWORD = os.environ.get("GMAIL_APP_PASSWORD")


def decode_subject(subject):
    if not subject:
        return "(No subject)"

    decoded_parts = decode_header(subject)
    result = ""

    for content, encoding in decoded_parts:
        if isinstance(content, bytes):
            result += content.decode(encoding or "utf-8", errors="replace")
        else:
            result += content

    return result


def get_email_body(message):
    body = ""

    if message.is_multipart():
        for part in message.walk():
            if part.get_content_type() == "text/plain":
                if part.get_content_disposition() == "attachment":
                    continue

                payload = part.get_payload(decode=True)

                if payload:
                    charset = part.get_content_charset() or "utf-8"
                    body += payload.decode(charset, errors="replace")

    else:
        payload = message.get_payload(decode=True)

        if payload:
            charset = message.get_content_charset() or "utf-8"
            body = payload.decode(charset, errors="replace")

    return body


def main():
    if not PASSWORD:
        print("Gmail App Password is not configured.")
        print("Set GMAIL_APP_PASSWORD in PowerShell first.")
        return

    imap = None

    try:
        imap = imaplib.IMAP4_SSL(IMAP_SERVER, 993)
        imap.login(EMAIL_ADDRESS, PASSWORD)

        print("Successfully connected to Gmail!")

        status, mailbox_data = imap.select("INBOX", readonly=True)

        if status != "OK":
            print("Could not open inbox.")
            return

        print("Inbox opened successfully!")

        status, search_data = imap.search(None, "ALL")

        if status != "OK":
            print("Could not fetch email list.")
            return

        # Analyze only the five most recent messages
        message_ids = search_data[0].split()[-5:]

        for msgnum in reversed(message_ids):

            status, data = imap.fetch(msgnum, "(RFC822)")

            if status != "OK":
                continue

            raw_email = next(
                (item[1] for item in data if isinstance(item, tuple)),
                None
            )

            if raw_email is None:
                continue

            message = email.message_from_bytes(raw_email)

            sender = message.get("From", "")
            subject = decode_subject(message.get("Subject"))
            body = get_email_body(message)

            # Send email details to analyzer.py
            result = analyze_email(subject, body, sender)

            print("\n================================")
            print("EMAIL RISK REPORT")
            print("================================")

            print("From:", sender)
            print("Subject:", subject)
            print("Risk Score:", result["score"], "/ 100")
            print("Risk Level:", result["label"])

            print("\nWarning Signs:")

            for reason in result["reasons"]:
                print("-", reason)

            print("================================")

    except Exception as error:
        print("Error:", error)

    finally:
        if imap is not None:
            try:
                imap.logout()
                print("\nGmail connection closed.")
            except Exception:
                pass


if __name__ == "__main__":
    main()
