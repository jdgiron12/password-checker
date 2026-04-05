import string

password = input("Enter your password: ")

score = 0
feedback = []

if len(password) >= 12:
    score += 25
elif len(password) >= 8:
    score += 15
else:
    feedback.append("Password should be at least 8 characters long")

if any(c.isupper() for c in password):
    score += 15
else:
    feedback.append("Add uppercase letters")

if any(c.islower() for c in password):
    score += 15
else:
    feedback.append("Add lowercase letters")

if any(c.isdigit() for c in password):
    score += 15
else:
    feedback.append("Add numbers")

if any(c in string.punctuation for c in password):
    score += 20
else:
    feedback.append("Add special characters (!@#$ etc.)")

if " " not in password:
    score += 10
else:
    feedback.append("Remove spaces from password")

print("\nPassword Score:", score, "/100")

if score < 40:
    print("Strength: WEAK")
elif score < 70:
    print("Strength: MEDIUM")
else:
    print("Strength: STRONG")

if feedback:
    print("\nSuggestions to improve:")
    for item in feedback:
        print("-", item)
else:
    print("\nExcellent password!")