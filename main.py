import random
import string

def generate_passowrd(min_length, numbers=True, special_chars=True):
    letters = string.ascii_letters
    digits = string.digits
    special_chars = string.punctuation

    characters = letters
    if numbers:
        characters += digits
    if special_chars:
        characters += special_chars

        pwd = ""
        meets_criteria = False
        has_number = False
        has_special_char = False

        while not meets_criteria or len(pwd) < min_length:
            new_char=random.choice(characters)
            pwd += new_char

            if new_char in digits:
                has_number = True
            elif new_char in special_chars:
                has_special_char = True

            meets_criteria = True
            if numbers:
                meets_criteria = has_number
            if special_chars:
                meets_criteria = meets_criteria and has_special_char

    return pwd

length = int(input("Enter the length of the password: "))
has_numbers = input("Include numbers? (y/n): ").lower() == 'y'
has_special_chars = input("Include special characters? (y/n): ").lower() == 'y'
pwd=generate_passowrd(length,has_numbers,has_special_chars)
print("Passowrd: ", pwd)