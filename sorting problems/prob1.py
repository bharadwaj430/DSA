
from collections import Counter

class Solution:
    def freqSorted(self, arr: list[int]) -> list[list[int]]:
        counts = Counter(arr)
        return [[num, counts[num]] for num in sorted(counts)]
