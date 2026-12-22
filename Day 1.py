numbers = [10, 25, 44, 11, 35, 80]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest number is:", largest)
