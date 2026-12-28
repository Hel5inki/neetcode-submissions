class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs = []
        self.backtrack(nums, target, combs, [], 0)
        return combs

    def backtrack(self, nums, target, combs, curr_combs, start):
        # if sum(curr_combs) == target:
        if target < 0: return
        if target == 0:
            combs.append(curr_combs.copy())
            return

        for i in range(start, len(nums)):
            curr_combs.append(nums[i])
            self.backtrack(nums, target - nums[i], combs, curr_combs, i)
            curr_combs.pop()