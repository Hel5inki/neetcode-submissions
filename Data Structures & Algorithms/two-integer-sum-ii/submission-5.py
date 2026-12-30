class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # ok today i am going to try this again and take advantage
        # of the fact that input array is sorted which means
        # we want a two pointer approach that maybe doesn't use a hash?
        # lets see...
        # if i start on the opposite ends we know the left side is the lesser
        # adn the right side is the greater number
        # if the sum of the two is less than the target then all we can
        # do to get closer to the target is move the left pointer forward
        # if the sum of the two is greater than the target we should try moving
        # the right pointer towards the left to reduce the sum
        # eventually we will find the target since there is a valid solution
        # the pointers only ever move n - 1 times at most, and then the other
        # would never move since we end when they cross so
        # time complexity would be O(n) and we don't store anything more than
        # constant space so space is O(1)

        l, r = 0, len(numbers) - 1

        while l < r:
            sum_ = numbers[l] + numbers[r]
            if sum_ == target:
                return [l + 1, r + 1]
            elif sum_ < target:
                l += 1
            else:
                r -=1
            
        # test case
        # [1,1] target = 2 result = [1,2]
        # [1,2,3,4,5] target = 5 result = [2,3]
        # [1,2,3,4,5] target = 7 result = [2,5]


