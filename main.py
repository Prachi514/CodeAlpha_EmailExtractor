import re

def extract_emails():
    try:
        with open("input.txt", "r") as file:
            content = file.read()

        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

        emails = re.findall(pattern, content)

        unique_emails = sorted(set(emails))

        with open("emails.txt", "w") as file:
            for email in unique_emails:
                file.write(email + "\n")

        print("===== EMAIL EXTRACTOR =====")
        print(f"Total emails found: {len(emails)}")
        print(f"Unique emails: {len(unique_emails)}")

        print("\nExtracted Emails:")

        for email in unique_emails:
            print(email)

        print("\nEmails saved successfully to emails.txt")

    except FileNotFoundError:
        print("Error: input.txt not found.")

extract_emails()
