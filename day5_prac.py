import math
import copy 
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]


# EXERCISES
"""
# LEVEL-1



lst = []
print(lst)

lst1 = ["Apple","Banana","Cherry","Guava","Strawberry"]
print(lst1)
print(len(lst1))


print("First item:", lst1[0])
print("Last Item:" , lst1[-1])
print("Middle Item:", lst1[int(len(lst1)/2)])




info_data = ["keerthana",25,5.3,"unmarried","India"]
print(it_companies)
print(len(it_companies))

first_company = it_companies[0]
last_company = it_companies[-1]
middle_company = it_companies[int(len(it_companies)/2)]

print(first_company)
print(last_company)
print(middle_company)

it_companies[5] = "JP Morgan"
print(it_companies)

it_companies.insert(2,"Deloitte")
print(it_companies)

it_companies.insert(int(len(it_companies)/2),"Wells fargo")
print(it_companies)
print(it_companies[2].upper())

x = ["#"]
print(it_companies + x)
it_companies.extend(x)
print(it_companies)

y = "Google" in it_companies
print(y)


it_companies.sort()
print(it_companies)
it_companies.sort(reverse=True)
print(it_companies)


print(it_companies[3:])
print(it_companies[:-4])

middle_part = int(len(it_companies)/2)
it_companies.pop(middle_part)
print(it_companies)

it_companies.pop(0)
print(it_companies)
it_companies.pop()
print(it_companies)
it_companies.clear()
print(it_companies)

del it_companies
print(it_companies)

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
front_end.extend(back_end)
print(front_end)
full_stack = front_end.copy()
print(full_stack)

#extra_tech = ["Python", "SQL"]
#full_stack.insert(4,extra_tech)
#print(full_stack) # ['HTML', 'CSS', 'JS', 'React', ['Python', 'SQL'], 'Redux', 'Node', 'Express', 'MongoDB']
redux_index = full_stack.index("Redux")
print(redux_index)

full_stack.insert(redux_index+1,"Python")
print(full_stack)
pyth_index = full_stack.index("Python")
full_stack.insert(pyth_index+1,"SQL")
print(full_stack)

# LEVEL-2

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)
min_age = ages[0]
max_age = ages[-1]
print(min_age)
print(max_age)

ages.append(min_age)
ages.append(max_age)
print(ages)

# median age 
median_age = (len(ages)//2)
print(ages[median_age])

# Avg age 
avg_age = sum(ages)/len(ages)
print(abs(int(avg_age)))

#range 
ages.sort()
min_ages = ages[0]
max_ages = ages[-1]
print(max_ages-min_ages)

val1 = abs(min_ages - avg_age)
val2 = abs(max_ages - avg_age)
print((val1 > val2))
print(val1 == val2)
print(val2 > val1)



countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];
len_of_countries = len(countries)
print(len_of_countries)
if len_of_countries%2==0:
    print(countries[0:(len_of_countries+1)//2])
    print(countries[(len_of_countries+1)//2:])
else:
    print(countries[0:(len_of_countries+2)//2])
    print(countries[(len_of_countries+2)//2:])

middle_country = len(countries)//2
print(countries[middle_country])


extra_countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
scandic_countries = extra_countries.copy()

scandic_countries.pop(0)
scandic_countries.pop(0)
scandic_countries.pop(0)
print(extra_countries)
print(scandic_countries)



"""


extra_countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']


China, Russia, USA ,*scandic_countries = extra_countries
print(scandic_countries)

