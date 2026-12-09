# Exercises 
"""
LEVEL-1:

"""
tpl = ()
tpl = ("Man","Woman","Female","Male")
tpl1 = ("Mom","Dad","Sis","Bro","Papa","Nana")
family = tpl + tpl1
print(family)
print(len(tpl1))
print(len(tpl))
print(len(family))



fruits = ("apple","banana","cherry","guava")
vegetables = ("brinjal","onion","potato","chilli")
animal_products = ("milk","eggs","butter")
food_stuff_tp = fruits + vegetables + animal_products
print(food_stuff_tp)
print(len(food_stuff_tp))

food_stuff_ls = list(food_stuff_tp)
middle_index = int(len(food_stuff_ls)/2)
middle_item = food_stuff_ls[middle_index]
print(food_stuff_ls[:middle_index])
print(food_stuff_ls[middle_index+1 :])


remove_first3 = food_stuff_ls[3:]
print(remove_first3)
remove_last3 = food_stuff_ls[:-3]
print(remove_last3)

del food_stuff_tp

#print(food_stuff_tp)  # NameError: name 'food_stuff_tp' is not defined

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print("Estonia" in nordic_countries)
print("Iceland" in nordic_countries)