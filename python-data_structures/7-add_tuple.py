#!/usr/bin/python3
def add_tuple(tuple_a=(), tuple_b=()):
    first = 0
    second = 0
    for i in tuple_a:
        if i == tuple_a[0]:
            first += i
        elif i == tuple_a[1]:
            second += i
    for k in tuple_b:
        if k == tuple_b[0]:
            first += k
        elif k == tuple_b[1]:
            second += k
    return (first, second)
