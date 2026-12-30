# simple calculator
# take 2 user inputs x and y, and add them together.
# error handling included

def sum(x, y):
    return int(x) + int(y)

# validate inputs and reprompt on failure!
while True:
    x = input("enter x: ")
    if x.isdigit():
        break
    print("x must be an integer")

while True:
    y = input("enter y: ")
    if y.isdigit():
        break
    print("y must be an integer")

z = sum(x, y)

print("The sum of", x, "and", y, "is", z)

