class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []

        # a str is an anagram of another str if it contains the same char freq as
        # the other str
        # so make a char freq mapping and check if curr str is unique by doing a
        # membership check on its char freq, append to existing array if found
        # otherwise create new key-value

        # m average length of each str
        # n is count of input strings
        # O(n * (m + 1)) = O(nm) 

        char_freqs = defaultdict(list)

        for str_ in strs:
            str_char_freq = frozenset(Counter(str_).items()) # making it immutable, does sort order matter idk?
            # i forgot to add .items() to include all the data in the frozenset!
            # if str_char_freq in char_freqs: dont need if statement because using defaultdict
            char_freqs[str_char_freq].append(str_)

        return [arr for _, arr in list(char_freqs.items())]


