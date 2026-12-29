class Solution:

  def maxPerimeter(self, arr):
    arr.sort()
    # Scan consecutive triplets from largest to smallest
    for i in range(len(arr) - 1, 1, -1):
      if arr[i - 2] + arr[i - 1] > arr[i]:
        return arr[i - 2] + arr[i - 1] + arr[i]
    return -1
