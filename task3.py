import re

def assess_password_strength(password):
    score = 0
    feedback = []


    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password must contain minimum 8 characters).")


    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")


    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number.")


    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one special character.")


    if score >= 6:
        strength = "Very Strong"
    elif score >= 4:
        strength = "Strong"
    elif score >= 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    return strength, feedback


pwd = input("Enter a password: ")
strength, tips = assess_password_strength(pwd)
print("Password Strength:", strength)
if tips:
    print("It must contain:")
    for tip in tips:
        print("-", tip)
