#!/usr/bin/python3
def print_last_digit(number):
    if number < 0:
        output = -(abs(number) % 10)
        print("{}".format(output))
        return output
    else:
        output = number % 10
        print("{}".format(output))
        return output
