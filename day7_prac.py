# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}


print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)

# Insert multiple IT companies at once to the set it_companies
it_companies.update(['JP Morgan','Deloitte'])
print(it_companies)

# Remove one of the companies from the set it_companies
it_companies.remove('Deloitte')
print(it_companies)

# Join A and B
C = A.union(B)
print(C)

# Find A intersection B
D = A.intersection(B)
print(D) 

# Is A subset of B
print(A.issubset(B))

# Are A and B disjoint sets
print(A.isdisjoint(B))

# Join A with B and B with A
E = A.union(B)
print(E)
E1= B.union(A)
print(E1)

# What is the symmetric difference between A and B
F = A.symmetric_difference(B)
print(F)

# Delete the sets completely
del A
print(A)
del B
print(B)



age = [22, 19, 24, 25, 26, 24, 25, 24]
# Convert the ages to a set and compare the length of the list and the set, which one is bigger?

print(len(age))
list_set = set(age)
print(len(list_set))

# I am a teacher and I love to inspire and teach people. 
# How many unique words have been used in the sentence? 
# Use the split methods and set to get the unique words.

sen = 'I am a teacher and I love to inspire and teach people.'
words = sen.split()
unique = set(words)
print(unique)