class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_dict = set()
        for num in nums:
            if num in nums_dict: return True
            nums_dict.add(num)
        return False

# time: O(n) - 2n to loop through nums and create nums_dict
# space: O(n) - n for nums_dict