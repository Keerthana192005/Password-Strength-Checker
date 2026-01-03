import re
def check_password_strength(password):
    score = 0

    # Length check
    if len(password) >= 8:
        score += 1

    # Uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1

    # Lowercase letter
    if re.search(r"[a-z]", password):
        score += 1

    # Digit
    if re.search(r"[0-9]", password):
        score += 1

    # Special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    return score
def get_strength_label(score):
    if score <= 1:
        return "Weak ❌"
    elif score <= 3:
        return "Medium ⚠️"
    elif score == 4:
        return "Strong ✅"
    else:
        return "Very Strong 🔐"
password = input("Enter your password: ")

score = check_password_strength(password)
strength = get_strength_label(score)

print("\nPassword Strength Report")
print("------------------------")
print(f"Password: {password}")
print(f"Score: {score}/5")
print(f"Strength: {strength}")
