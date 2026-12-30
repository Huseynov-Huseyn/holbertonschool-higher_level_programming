#!/usr/bin/python3
def uppercase(str):
    output = ""
    for i in range(len(str)):
        character = str[i]
        if character.isdigit() or character == " ":
            output = output + character
            continue
        number = ord(character)
        if 96 <= number <= 122:
            output = output + chr(number - 32)
        else:
            output = output + chr(number)

    print("{}".format(output))
