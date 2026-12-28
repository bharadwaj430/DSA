#Two Pointers is a problem-solving technique in which we use two variables (pointers) to track two different positions in a list or array.


#1 Two Sum – Sorted Array
#Find whether two numbers add up to target.

numbers = [2, 7, 11, 15]
target = 9

left = 0
right = len(numbers) - 1

while left < right:

    # What is the sum of the two pointer elements?
    current_sum = numbers[left] + numbers[right]

    # What should happen if the sum equals target?
    if current_sum == target:
        print(True)
        break

    # What should happen if the sum is smaller?
    elif current_sum < target:
        left += 1

    # What should happen if the sum is greater?
    else:
        right -= 1

else:
    print(False)


