name = 'henry'
age = 30
is_new = True

print(name, age, is_new)

name = input('what is your name? ')
color = input('what is your favorite color? ')
print(name + ' likes ' + color)

birth_year = input('what is your birth year? ')
age = 2025 - int(birth_year)
print(age)

print(name + ' is ' + str(age) + ' years old and likes ' + color + '.')

weight_lbs = input('weight (lbs): ')
weight_kg = int(weight_lbs) * 0.45
print(weight_kg)

print(name + ' is ' + str(age) + ' years old and likes ' + color + ' and also weighs ' + str(weight_kg) + ' kg.')

i = 1
while i <= 5:
    print('*' * i) 
    i = i + 1
print("Done")