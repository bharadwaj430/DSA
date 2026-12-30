#Given an array of integers, return an array where each element is the sum of all elements from index 0 to that index.
def runningSum(nums):
    prefix = []

    total = 0

    for num in nums:
        total += num
        prefix.append(total)

    return prefix


nums = [1, 2, 3, 4]
print(runningSum(nums))