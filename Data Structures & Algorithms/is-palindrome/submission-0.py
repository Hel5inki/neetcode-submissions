class Solution:
    def isPalindrome(self, s: str) -> bool:
        # ok immediately i know if we use two
        # pointers we can start from the front
        # and back ensuring a match is
        # continuosly found

        # l, r = 0, len(s) - 1

        # while l < r: # if odd length middle is handled
        #     if s[l] != s[r]:
        #         return False
        # return True

        # # my first attempt failed because i did not account for whitespace

        # l, r = 0, len(s) - 1

        # while l < r: # if odd length middle is handled
        #     if s[l] == " ":
        #         l + 1
        #         continue
        #     if s[r] == " ":
        #         r - 1
        #         continue
        #     if s[l] != s[r]:
        #         return False
        # return True

        # failed because i wasnt considering lower vs upper case

        # l, r = 0, len(s) - 1

        # while l < r: # if odd length middle is handled
        #     if s[l] == " ":
        #         l + 1
        #         continue
        #     if s[r] == " ":
        #         r - 1
        #         continue
        #     if s[l].lower() != s[r].lower():
        #         return False
        # return True

        # failed because i was not considering only alphanumeric characters

        l, r = 0, len(s) - 1

        while l < r: # if odd length middle is handled
            if not s[l].isalnum():
                l += 1
                continue
            if not s[r].isalnum():
                r -= 1
                continue
            if s[l].lower() != s[r].lower():
                return False
            l += 1 # failed because i forgot these two moves i also failed because this used to r += 1
            r -= 1
        return True

