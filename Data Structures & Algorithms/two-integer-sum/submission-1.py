class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a dict where a key is: target - num
        # and the value is the index of that key
        seen = defaultdict(int)

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i