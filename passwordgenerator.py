import secrets
import string

def generate_password(length=15):
    alphabet = string.ascii_letters + string.digits 
    return ''.join(secrets.choice(alphabet) for _ in range(length))

print(generate_password())
