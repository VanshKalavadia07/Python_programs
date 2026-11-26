import re

def validate_password(password):
    # At least 1 uppercase letter, 1 digit, and 1 special character
    pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&*!]).+$'
    if re.match(pattern, password):
        return f"{password} - Valid password"
    else:
        return f"{password} - Invalid password"

# Sample Input
passwords = ["Python@123", "python123"]

for pwd in passwords:
    print(validate_password(pwd))
