def smallestMultiple(n):
    if n % 2 == 0:
        return n
    else:
        return n * 2

n = int(input())
print(smallestMultiple(n))
