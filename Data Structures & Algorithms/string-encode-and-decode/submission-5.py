class Solution:

    def encode(self, strs: List[str]) -> str:
        # test case
        # delimeter in str
        # ["#hi", "world#"] expected: "2#hi5#world"
        # 2 digit length
        # ["mississippi", "hi"] expected: "11#mississippi2#hi"
        # empty strings
        # ["", "", ""] expected: "0#0#0#"
        return "".join(f'{len(w)}#{w}' for w in strs)
        # time: O(l) where l is the length of characters in the input
        # space: O(l) where l is the length of characters in the input because of join function

    def decode(self, s: str) -> List[str]:
        result = []
        print(s)
        i = 0
        while i < len(s):
            delim = s.index('#', i)
            print(i)
            print(delim)
            length = int(s[i: delim])
            word = s[delim + 1: delim + 1 + length]
            result.append(word)
            # needed to move i forward duh
            i = delim + 1 + length

        return result