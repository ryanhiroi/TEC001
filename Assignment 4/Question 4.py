import re


def redact_phone_numbers(document):
    return re.sub(r"\+84\d{9}|\d{10}", "[REDACTED]", document)


document = input("Enter a document: ")
print(redact_phone_numbers(document))
