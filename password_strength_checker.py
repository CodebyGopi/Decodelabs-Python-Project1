import string

password = input("Enter your password: ")

score = 0

# Length Check
if len(password) >= 8:
    score += 1

# Uppercase Check
if any(char.isupper() for char in password):
    score += 1

# Number Check
if any(char.isdigit() for char in password):
    score += 1

# Symbol Check
if any(char in string.punctuation for char in password):
    score += 1

# Strength Evaluation
if score <= 1:
    print("Password Strength: WEAK")
elif score <= 3:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")