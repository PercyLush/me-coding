# Your task is to write a program which:

# asks the user for one line of text to encrypt;
# asks the user for a shift value (an integer number from the range 1..25 - note: you should force the user to enter a valid shift value (don't give up and don't let bad data fool you!)
# prints out the encoded text.


def caesar_encrytion(Text: str, digit: int) -> str:
    def algorithm_add(start_number: int, value: int, stop_number: int) -> str:
        """
        Add the distance value to encrytion
        """
        if value < stop_number:
            char = chr(value)
        else:
            value = start_number + (value - stop_number)
            char = algorithm_add(start_number, value, stop_number)
        return char
    
    letters = list(Text)
    new_password = ""
    for letter in letters:
        letter_unicode = ord(letter)
        new_letter = None
        if letter.islower():
            distance = ord(letter) + int(digit)
            if letter_unicode >= 97 and letter_unicode <= 123:
                new_letter = algorithm_add(97, distance, 123)
        elif letter.isupper():
            distance = ord(letter) + int(digit)
            if letter_unicode >= 65 and letter_unicode <= 91:
                new_letter = algorithm_add(65, distance, 91)

        if new_letter:
            new_password += new_letter
        else:
            new_password += letter

    return new_password

string_input = input("Enter Text: ")
value_input = input("Enter Encrytion Number: ")

isNumber = False
while not isNumber:
    try:
        number = int(value_input)
        if number > 0 and number < 26:
            isNumber = True
        else:
            value_input = input("Try Different Number (1 - 25): ")
    except ValueError:
        value_input = input("Enter Valid Number: ")

number = int(value_input)
encrypted_password = caesar_encrytion(string_input, number)
print(encrypted_password)