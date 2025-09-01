course = '''
hello
kjhgh
ng

'''
print(course)

course = 'Hello world'
print(course[1:-1])

is_hot = False
is_cold = False
if is_hot:
    print("It's a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It's a cool day")
    print("Wear warm clothes")
else:
    print("it's a wonderful day")


    a = 20
    b = 200
    if a < b:
        print("a is less than b")

        price_house = 1000000
        buyer_has_good_credit = False
        buyer_has_bad_credit = False

        if buyer_has_good_credit:
            print("You need to put down 10%")
        elif buyer_has_bad_credit:
            print("You need to put down 20%")
        else:
            print("drop a down payment")

price = 1000000
has_good_credit = True
if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price
    print(f"Down payment: ${down_payment}")

has_high_income = True
has_good_credit = True

if has_high_income and has_good_credit:
    print("You can afford this house") 