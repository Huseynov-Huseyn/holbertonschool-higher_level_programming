#!/usr/bin/python3
def multiple_returns(sentence):
    if len(sentence) != 0:
        new_tuple = tuple(sentence)
        return len(new_tuple), new_tuple[0]
    return 0, None
