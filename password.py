import random
import string

# Generate password
def generate_password():
    length = int(input("Enter password length: "))

    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))

    print(" Generated Password:", password)

# Check password strength
def check_strength():
    password = input("Enter password to check: ")

    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    if strength == 5:
        print("Strong Password")
    elif strength >= 3:
        print("Medium Password")
    else:
        print("Weak Password")

# Main menu
def main():
    while True:
        print("\n===== Password Tool =====")
        print("1. Generate Password")
        print("2. Check Strength")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            generate_password()
        elif choice == "2":
            check_strength()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

# Run program
main()