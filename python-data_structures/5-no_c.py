#!/usr/bin/python3
def no_c(my_string):
    new_string = ""
    for key, value in enumerate(my_string):
        if value == "c" or value == "C":
            continue
        else:
            new_string += value
    return new_string
