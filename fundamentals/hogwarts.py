# Dict practice: hogwarts.py
# you have a list of students and their houses (on paper)
# create a dictionary that maps each student to their house

students = {
    "Harry Potter": "Gryffindor",
    "Ron Weasley": "Gryffindor",
    "Hermione Granger": "Gryffindor",
    "Draco Malfoy": "Slytherin"
}

print(students) # print the students and their values [map format]

# print student and their house
for student in students: 
    print(student, "is in", students[student])

# print student Harry's house
print(students["Harry Potter"]) 

# iterates over just the keys
for student in students:
    print(student)