import random
import string

def check_password_strength(password):
    issues = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        issues.append("Password must be at least 8 characters long.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        issues.append("Add at least one uppercase letter.")

    if any(char.islower() for char in password):
        score += 1
    else:
        issues.append("Add at least one lowercase letter.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        issues.append("Include at least one digit.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        issues.append("Include at least one special character.")

    # Strength Label
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "strength": strength,
        "issues": issues
    }


def generate_strong_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password