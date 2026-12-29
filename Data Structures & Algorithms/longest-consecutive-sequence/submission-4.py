class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # i know the solution involves identifying the beginning of sequences
        # by assuming the current num is the beginning of a sequence if it 
        # is not apart of the current one
        # but i never saw the solution to be able to implement it in 5 minutes
        # looked at hint #3
        nums_set = set(nums)

        curr_arr = []
        longest_seq = 0
        for num in nums_set:
            if num - 1 in nums_set:
                continue
            length = 1
            while num + length in nums_set:
                length += 1
            longest_seq = max(longest_seq, length)
        return longest_seq
            