num = [6, 2, 1, 9, 7, 9]

largest = num[0]
secLargest = num[0]

for n in num:
    if n > largest:
        largest = n
        
for n in num:
    if n > secLargest:
        if n == largest:
            continue
        else:
            secLargest = n

print("Largest :", largest)
print("Second largest :", secLargest)
