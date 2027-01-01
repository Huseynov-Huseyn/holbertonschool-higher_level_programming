#!/usr/bin/python3
def element_at(my_list, idx):
    for index, value in enumerate(my_list):
        if value == idx:
            return index
    return None
