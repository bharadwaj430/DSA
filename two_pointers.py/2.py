#2 reverse a string

chars = ["h", "e", "l", "l", "o"]

left = 0
right = len(chars) - 1

while left < right:

    # Swap the left and right elements
    chars[left], chars[right] = chars[right], chars[left]

    # Move both pointers towards the center
    left += 1
    right -= 1

print(chars)

