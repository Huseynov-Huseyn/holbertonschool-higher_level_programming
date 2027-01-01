#!/usr/bin/python3
def print_matrix_integer(matrix=[[]]):
    for row_number in range(len(matrix)):
        for column_number in range(len(matrix[0])):
            if column_number == len(matrix[0]) - 1:
                print("{:d}".format(matrix[row_number][column_number]), end="")
            else:
                print("{:d}".format(matrix[row_number][column_number]), end=" ")
        print("$")
