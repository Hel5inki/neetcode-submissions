class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        return sorted(freq, key=freq.get, reverse=True)[:k]

        # i remembered this from the flash cards
        # totally forgot to think about the bucket sort solution
        # this is time: O(nlogn) due to the sort
        # this is space: O(n) due to the counter