Temperature = 30
if Temperature > 30:
    print("It's a hot day")
elif Temperature < 10:
    print("It's a cold day")
else:
    print("It's a pleasant day")

name = 'an'
if len(name) < 3:
    print("Name must be at least 3 characters long")
elif len(name) > 50:
    print("Name must be at most 50 characters long")
else:
    print("Name looks good")

weight = int(input('weight: '))
unit = input('(L)bs/(K)g: ')
if unit.upper() == 'L':
        converted = weight * 0.45
        print(f"you are: {converted} kilos")
else:
        converted = weight / 0.45
        print(f"you are: {converted} pounds")


        guess = 9
        guess_count = 0
        guess_limit = 3
        while guess_count < guess_limit:
            guess_input = int(input(' guess: '))
            guess_count += 1
            if guess_input == guess:
                print("You win!")
                break
        else:
            print("You lose! hehehe")

command = ""
while command != "quit":
    command = input(">").lower()
    if command == "start":
        print("car started")
    elif command == "stop":
        print("car stopped")
    elif command == "quit":
        print("quitting...")
    else:
        print("Sorry, I didn't understand that.")

command = ""
started = False
while True:
    command = input(">").lower()
    if command == "start":
        if started:
            print("car is already started")
        else:
            started = True
            print("car started")
    elif command == "stop":
        if not started:
            print("car is already stopped")
        else:
            started = False
            print("car stopped")
    elif command == "help":
        print("Available commands:")
        print("start - to start the car")
        print("stop - to stop the car")
        print("quit - to quit the application")
    elif command == "quit":
        print("quitting...")
        break
    else:
        print("Sorry, I didn't understand that.")