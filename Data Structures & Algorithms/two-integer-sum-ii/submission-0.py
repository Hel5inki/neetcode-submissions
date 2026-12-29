class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted array so 2 pointers or binary search problem likely
        # we can store a previously seen num and it's index in a hash table
        # then if we find the current num's complement in the seen table
        # we have found our pair
        # we will need to store the indices in the hash table as well for
        # retrieval
        # can't store the index in the key because we won't have it for search
        # has to be part of the value so we can do key=num, value = index
        seen = {}

        for i, num in enumerate(numbers):
            complement = target - num
            if complement in seen:
                return [seen[complement] + 1, i + 1]
            seen[num] = i
        return

