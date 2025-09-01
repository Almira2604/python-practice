# class Fish:
#     all_fishes =[]
#     def __init__(self, name, dangerous):
#         self.name = name
#         self.dangerous = dangerous
#         Fish.all_fishes.append(self)

#     def wicked(cls):
#         for fish in cls.all_fishes:
#             if fish.dangerous:
#                 print(f"\n {fish.name} is very dangerous")
#             else:
#                 print(f"{fish.name} is not dangerous")


# # fish1 = Fish("shark", True)
# # fish2 = Fish("Dolphin", False)
# # fish3 = Fish("saLmon", False)
# # fish4 = Fish("jelly Fish", True)

# # fish1.wicked()
# # fish2.wicked()
# # fish3.wicked()
# # fish4.wicked()

# while True:
#     name = input("Enter the name of the fish (or if you're done type done): ")
#     if name.lower() == "done":
#         break

#     danger = input("Is it dangerous, yes/no?: ").lower()
#     if danger == "yes":
#         dangerous = True
#     else:
#         dangerous = False

#     Fish(name, dangerous)

# Fish.wicked()


class Fish:
    all_fishes = []

    def __init__(self, name, dangerous):
        self.name = name
        self.dangerous = dangerous
        Fish.all_fishes.append(self)

    @classmethod
    def wicked(cls):
        for fish in cls.all_fishes:
            if fish.dangerous:
                print(f"\n{fish.name} is very dangerous")
            else:
                print(f"{fish.name} is not dangerous")


# User input loop
while True:
    name = input("Enter the name of the fish (or type 'done' to finish): ")
    if name.lower() == "done":
        break

    danger = input("Is it dangerous, yes/no?: ").lower()
    dangerous = True if danger == "yes" else False

    Fish(name, dangerous)

# Print dangerous status of all fishes
Fish.wicked()
