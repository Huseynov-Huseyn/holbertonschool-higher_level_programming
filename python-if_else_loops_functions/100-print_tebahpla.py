#!/usr/bin/python3
import string

ascii_table = string.ascii_lowercase
for i in reversed(range(len(ascii_table))):
    letter = ascii_table[i]
    if i % 2 == 0:
        letter = letter.upper()
    print("{}".format(letter), end="")
