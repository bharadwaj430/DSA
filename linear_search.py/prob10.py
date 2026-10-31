#find the smallest element
arr = [18, 7, 25, 3, 12]

smallest = arr[0]

for i in range(1, len(arr)):
    if arr[i] < smallest:
        smallest = arr[i]

print(smallest)