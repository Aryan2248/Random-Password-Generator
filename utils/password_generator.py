import random
import string

def generate_password(length, lowercase, uppercase, digits, symbols):
    chars = ""

    if lowercase:
        chars += string.ascii_lowercase
    if uppercase:
        chars += string.ascii_uppercase
    if digits:
        chars += string.digits
    if symbols:
        chars += string.punctuation

    if not chars:
        return "Please select at least one option."

    return ''.join(random.choice(chars) for _ in range(length))