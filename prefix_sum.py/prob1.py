#Prefix Sum is a technique where we calculate the cumulative sum of array elements and store it in another array.
numbers = [2, 4, 6, 8, 10]

prefix = []

total = 0

for num in numbers:
    total += num
    prefix.append(total)

print(prefix)