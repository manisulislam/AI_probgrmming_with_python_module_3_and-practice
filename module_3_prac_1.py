# Read emails from file
with open("emails.txt", "r") as file:
    emails = file.readlines()

# Clean emails
cleaned_emails = []

for email in emails:
    email = email.strip().lower()   # remove spaces & convert to lowercase
    cleaned_emails.append(email)

# Remove duplicates using set
unique_emails = list(set(cleaned_emails))

# Sort alphabetically
unique_emails.sort()

# Save to new file
with open("unique_emails.txt", "w") as file:
    for email in unique_emails:
        file.write(email + "\n")

print("Cleaned emails saved to unique_emails.txt")