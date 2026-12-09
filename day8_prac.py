dog = {}

dog= {'name': 'Risu', 
      'Color': 'Black',
      'Breed': 'Poodle',
      'age': 3,
      'legs': 4
}

student_dic = {
    'first_name': 'Keerthana',
    'last_name': 'Ar',
    'gender': 'female',
    'age': 25,
    'marital_status': 'Single',
    'skills': ['cooking', 'painting'],
    'country': 'India',
    'city': 'Hyd',
    'address': {
        'street': '4 southside',
        'zip_code': 12561
    }
}
print(student_dic)
# Get the length of the student dictionary
print(len(student_dic))
# Get the value of skills and check the data type, it should be a list
print(student_dic['skills'])

# Modify the skills values by adding one or two skills
student_dic['skills'].append('reading')
student_dic['skills'].append('sleeping')
print(student_dic['skills'])

keys = student_dic.keys()
print(keys)
values = student_dic.values()
print(values)

# Change the dictionary to a list of tuples using items() method
print(student_dic.items())

# Delete one of the items in the dictionary
del student_dic['skills']
print(student_dic)
print(dog)

# Delete one of the dictionaries
del dog

print(dog)