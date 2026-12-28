from collections import defaultdict # had to look this up
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # if i compare each anagram to the rest its going to have very high
        # expected time complexity, so we need to find a way to use a set/hash
        # im wondering if i just sort each string and then check the dict
        # if its already inside of it, and if not add the sorted string as the
        # key and the unsorted string as another member of the str[] value
        # that would be n * n log n
        # wondering if we can take advantage of our earlier 2 pointer solution
        # to drop the n log n?
        # i could visit each str, check if ?? i am looking at hint 1. Hint 1 wasnt helpful it just reiterated my current solution
        # i looked at hint 2 and realized i was thinking about palindromes
        # by hint 2 clearly we can use a Counter of each str as a hash key
        # and the value be the original strs that match that Counter
        # then iterate through each value of the dict as an array and our answer
        # strs_by_char_freq = defaultdict(list) #had to lookup how to use list

        # for str_ in strs:
        #     str_char_freq = Counter(str_)

        #     #if str_char_freq in strs_by_char_freq:
        #     strs_by_char_freq[str_char_freq].append(str_) # this clearly did not work as we have a Counter as a dict key which is illegal so I had to google to figure out that i need a list of tuples and fixed size freq array of the alphabet for each str
        #     #else:

        # return list(strs_by_char_freq.values()) # had to google how to get values as a list

        strs_by_char_freq = defaultdict(list)

        for str_ in strs:
            count = [0] * 26
            for char in str_:
                count[ord(char) - ord('a')] += 1 # wouldnt have known this w/o google
            strs_by_char_freq[tuple(count)].append(str_)

        return list(strs_by_char_freq.values())
