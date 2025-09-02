import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):

    character_pool = ''
    if use_upper:
        character_pool += string.ascii_uppercase
    if use_lower:
        character_pool += string.ascii_lowercase
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    if not character_pool:
        return "❌ Error: No character types selected."
    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password

def get_yes_no_input(prompt):
    while True:
        choice = input(prompt + " (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            return True
        elif choice in ['n', 'no']:
            return False
        else:
            print("❌ Please enter 'y' or 'n'.")

def main():
    print("🔐 Welcome to the Python Password Generator!")

    try:
        length = int(input("Enter desired password length (e.g. 12): "))
        if length <= 0:
            print("❌ Length must be a positive integer.")
            return
    except ValueError:
        print("❌ Invalid input. Please enter a number.")
        return

    print("\nInclude the following in your password:")
    use_upper = get_yes_no_input("✅ Uppercase letters (A-Z)?")
    use_lower = get_yes_no_input("✅ Lowercase letters (a-z)?")
    use_digits = get_yes_no_input("✅ Numbers (0-9)?")
    use_symbols = get_yes_no_input("✅ Special characters (!@#$ etc)?")

    password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    print("\n🔑 Your generated password:")
    print(password)

if __name__ == "__main__":
    main()
