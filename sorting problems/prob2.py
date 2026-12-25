#2
class Solution:
    def alternateSort(self, arr):
        # code here
        arr.sort()
        res = []
        left, right = 0, len(arr) - 1

        while left <= right:
            res.append(arr[right])
            if left != right:
                res.append(arr[left])
            left += 1
            right -= 1

        return res
