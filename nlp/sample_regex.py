import re

text = "My phone number is 9876543210 and email is test@gmail.com"

# Find phone numbers
phones = re.findall(r'\d{10}', text)

# Find email
emails = re.findall(r'\S+@\S+', text)

print("Phone:", phones)
print("Email:", emails)
