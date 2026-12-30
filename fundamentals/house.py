# House sorting program

# ask user for their name and sort them
# into the apporpriate house at Hogwarts

# read input and strip whitespace, then title case it.

name = input("Sorting Hat: What's your first and last name? ").strip().title()

match name:
    case "Harry Potter" | "Ron Weasley" | "Hermione Granger":
        print("Gryffindor")
    case "Draco Malfoy":
        print("Slytherin")
    case _:
        print("M... Muggle? You don't belong here!")