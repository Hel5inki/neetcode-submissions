class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []

        #as we discussed i have seen this problem in the past, but as far as our current interview
        # prep this is a new pattern, prefix/postfix "sums" we should take care

        #each element in output is the product of all nums in the input except that indice's
        # element
        # visit each element L->R at index i
        # update ltr[i] each time you visit an elemnt to be equal to ltr[i-1] or 1 if none
        # multiplied by input[i-1] (skip multiplying if no previous element)

        # like so
        # [1,2,4,6]
        # [a,b,c,d]

        # a = 1
        # b = a * 1
        # c = b * 2
        # d = c * 4

        # ltr = [1,1,2,8]

        # visit each element R -> L at index i (i starts at length - 1)
        # update rtl[i] each time you visit an elemnt to be equal to rtl[i+1] or 1 if none
        # multiplied by input[i+1] (skip multiplying if no previous element)

        #  [1,2,4,6]
        #  rtl = [a,b,c,d]

        # d = 1
        # c = d * 6
        # b = c * 4
        # a = b * 2
        # rtl = [48,24,6,1]

        # now all you need to do is combine them
        # output[i] = ltr[i] * rtl[i]

        ltr = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                ltr[i] = 1
            else:
                ltr[i] = ltr[i-1] * nums[i-1]
        
        # print(ltr)

        rtl = [1] * len(nums)
        for i in reversed(range(len(nums))):
            if i == len(nums) - 1:
                rtl[i] = 1
            else:
                rtl[i] = rtl[i+1] * nums[i+1]

        # print(rtl)

        output = [1] * len(nums)

        for i in range(len(nums)):
            output[i] = ltr[i] * rtl[i]

        return output

        # time complexity: O(3n) because 3 passes but simplifies to O(n) where n is number of ints in num
        # i didnt test an input on my code but did the mental test written in the comments above?
        # space complexity: O(2n) because we store identical sized arrays ltr and rtl 



