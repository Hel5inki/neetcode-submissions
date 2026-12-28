class Solution:

    def encode(self, strs: List[str]) -> str:
        # lengthDelimiterWord
        return "".join(f'{len(w)}#{w}' for w in strs)
        # remember that line from anki

    def decode(self, s: str) -> List[str]:
        result = []
        ptr = 0
        while ptr < len(s):
            next_delimeter = s.index('#', ptr) # 0
            w_length = int(s[ptr: next_delimeter]) # 0, delim
            ptr = next_delimeter + w_length + 1 # not sure why i need +1 here and why this doesnt mess up word's value
            word = s[next_delimeter + 1: ptr]
            result.append(word)
        return result
        # i need a python function to grab the part of teh string up to the first '#'
        # thinking of split maybe but not sure what exists for me to use
        # then i need a python function to grab the string beginning after '#' and through the length recorded
        # repeat for rest of the string
        # need help here

# [5,#,a,p,p,l,e]
# delim = 1
# length = 5
# s[2, 7]
# a,p,p,l,e

# time: encode: O(n) where n is number of characters in input strs, decode: O(n)
# space: encode: O(1) no additional storage needed besides result, decode: O(1)

# Test cases
# ["5#apple", "apple"]
# ["5#apple", "#5apple"]
# [""]
# []