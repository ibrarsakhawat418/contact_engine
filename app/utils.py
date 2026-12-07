import re


def normalize_phone(phone):
    """
    Convert common Pakistani mobile formats to one standard format.

    Examples:
      0300-1234567   -> +923001234567
      +92 300 1234567 -> +923001234567
      0092 300 1234567 -> +923001234567
    """
    if not isinstance(phone, str):
        raise ValueError("Phone number must be text.")

    digits = re.sub(r"\D", "", phone)

    if digits.startswith("0092"):
        digits = digits[4:]
    elif digits.startswith("92"):
        digits = digits[2:]
    elif digits.startswith("0"):
        digits = digits[1:]

    # Pakistani mobile numbers have 10 digits after the country code,
    # beginning with 3 (for example, 3001234567).
    if len(digits) != 10 or not digits.startswith("3"):
        raise ValueError("Enter a valid Pakistani mobile number, e.g. 03001234567.")

    return "+92" + digits


def validate_name(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name cannot be empty.")
    return name.strip()


def validate_email(email):
    email = (email or "").strip()
    if email and ("@" not in email or "." not in email.split("@")[-1]):
        raise ValueError("Enter a valid email address or leave it empty.")
    return email
