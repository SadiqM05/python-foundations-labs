# Hogwarts.py2
# create a list of students, their houses, and their patronus
# print it out and separate by comma 

students = [
    {"name": "Harry Potter", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron Weasley", "house": "Gryffindor", "patronus": "Jack Russell Terrier"},
    {"name": "Hermione Granger", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Draco Malfoy", "house": "Slytherin", "patronus": None}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
