# practicing using exceptions with try... except...

def main():
    x = get_int()
    print(f"x is {x}")
    
def get_int():
    while True:
        try:
            x = int(input("Enter a number: "))
        except ValueError:
            print("That's not a valid number!")
        else:
            return x

main()