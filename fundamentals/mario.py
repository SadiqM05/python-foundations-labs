# mario.py
# create mario levels with blocks ("#") and spaces

def main():
    print_square(7)

''' 
optimize this!

def print_square(size):
    # for each row in square
    for i in range(size):
        # for each brick in row
        for j in range(size):
            # print brick
            print("#", end="")
        print()
'''

def print_square(size):
    for i in range(size):
        print_row(size)

def print_row(width):
    print("#" * width)

main()