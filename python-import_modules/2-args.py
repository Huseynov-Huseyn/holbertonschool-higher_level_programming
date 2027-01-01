#!/usr/bin/python3
from sys import argv

if __name__ == "__main__":
    count = len(argv) - 1
    if count == 0:
        print("0 arguments.")
    else:
        for i in range(1, count + 1):
            print("{}: {}".format(i, argv[i]))
