import random
import string

print("=== Welcome to the PyPassword Generator (Advanced Pro) ===")

def check_strength(length, has_upper, has_lower, has_digits, has_symbols):
    # Strength score calculate karne ka logic
    score = 0
    if length >= 12: score += 2
    elif length >= 8: score += 1
    
    if has_upper: score += 1
    if has_lower: score += 1
    if has_digits: score += 1
    if has_symbols: score += 1

    if score >= 5: return "STRONG 💪"
    elif score >= 3: return "MEDIUM ⚖️"
    else: return "WEAK ⚠️"

while True:
    try:
        # 1. Customization: Length poochna
        length = int(input("Enter password length (Minimum 8): "))
        if length < 8:
            print("❌ Error: Length must be at least 8 characters!\n")
            continue
    except ValueError:
        print("❌ Error: Please enter a valid number!\n")
        continue

    # 2. Advanced Rules: User se choices lena (Yes/No)
    print("\nSelect your character constraints (y/n):")
    use_upper = input("Include Uppercase Letters (A-Z)? ").lower() == 'y'
    use_lower = input("Include Lowercase Letters (a-z)? ").lower() == 'y'
    use_digits = input("Include Numbers (0-9)? ").lower() == 'y'
    use_symbols = input("Include Special Symbols (@, #, $...)? ").lower() == 'y'

    # Characters ka pool banana user ke choice ke hisab se
    char_pool = ""
    if use_upper:   char_pool += string.ascii_uppercase
    if use_lower:   char_pool += string.ascii_lowercase
    if use_digits:  char_pool += string.digits
    if use_symbols: char_pool += string.punctuation

    # Validation: Agar user ne sabko 'n' kar diya ho
    if not char_pool:
        print("❌ Error: You must select at least one character type!\n")
        continue
    break

# Random password generate karna
password = "".join(random.choice(char_pool) for _ in range(length))

# 3. Strength Feedback evaluate karna
strength = check_strength(length, use_upper, use_lower, use_digits, use_symbols)

# Final Output print karna
print("\n" + "="*40)
print(f"Generated Password : {password}")
print(f"Password Strength  : {strength}")
print("="*40)