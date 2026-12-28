# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        self.quickSort_helper(pairs, 0, len(pairs) - 1)
        return pairs

    def quickSort_helper(self, pairs: List[Pair], s: int, e: int):
        if e - s + 1 <= 1:
            return
        pivot = pairs[e]
        left = s

        #O(n) traversal
        for i in range(s, e):
            if pairs[i].key < pivot.key:
                # swap i and left
                pairs[i], pairs[left] = pairs[left], pairs[i]
                left += 1
        # swap pivot with left
        pairs[e], pairs[left] = pairs[left], pairs[e]

        #O(logn) Partitioning
        self.quickSort_helper(pairs, s, left - 1)
        self.quickSort_helper(pairs, left + 1, e)
