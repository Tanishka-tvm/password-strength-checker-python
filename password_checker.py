def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("at least 8 characters")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("an uppercase letter")

    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("a lowercase letter")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("a number")

    special_characters = "!@#$%^&*()"
    if any(char in special_characters for char in password):
        score += 1
    else:
        feedback.append("a special character")

    if score <= 2:
        return "Weak", feedback
    elif score <= 4:
        return "Medium", feedback
    else:
        return "Strong", feedback

user_password = input("Enter your password: ")
strength, feedback = check_password_strength(user_password)

print("Password strength:", strength)

if feedback:
    print("Missing:")
    for item in feedback:
        print("-", item)
input("\nPress Enter to exit...")

