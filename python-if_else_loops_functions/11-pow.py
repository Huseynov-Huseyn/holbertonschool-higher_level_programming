#!/usr/bin/python3
def pow(a, b):
    output = 1
    if b == 0:
        return 1
    elif b < 0:
        output = float(output)
        for i in range(abs(b)):
            output /= a
        return output
    else:
        for i in range(b):
            output *= a
        return output
