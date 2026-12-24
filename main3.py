students = {
    'S 001': ['Math', 'Computer Science'],
    'S 002': ['Math', 'English'],
    'S 003': ['Philosophy', 'English', 'Physical training']
}

print(students)

new_students = {}

for key, value in students.items():
    new_key = key.replace(' ', '')
    new_students[new_key] = value

print(new_students)
