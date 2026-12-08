class Solution:
   

    def appendCharacters(self, s: str, t: str) -> int:
        i = j = 0
        # walk s once; advance j whenever we match t[j]
        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                j += 1
            i += 1
        # j = how many chars of t are already a subsequence
        return len(t) - j

    # def appendCharacters(self, s: str, t: str) -> int:
    #     i = 0
    #     for j in range(len(s)):
    #         if i < len(t) and t[i] == s[j]:
    #             i += 1
    #     return len(t) - i

        