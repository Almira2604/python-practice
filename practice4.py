# # For loops
# for items in ["Mosh", "ebi", "Almira"]:
#     print(items)

# for item in range(5, 10, 2):
#         print(item)

#         prices = [10, 40, 20]

#         total = 0
#         for price in prices:
#             total += price
#             print(f"Total: {total}")

#             for x in range(4):
#                 for y in range(2):
#                     print(f"({x}, {y})")
numbers = [2, 2, 2, 2, 5]
for x_count in numbers:
    output = ''
    for count in range(x_count):
        output += 'x'
    print(output)

numbers = [5, 2, 5, 2, 2]   
numbers.clear()
print(numbers)

numbers = [5, 2, 5, 2, 2]
numbers_unique = []
for number in numbers:
    if number not in numbers_unique:
        numbers_unique.append(number)
print(numbers_unique)