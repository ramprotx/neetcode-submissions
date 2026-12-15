class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowed = set(allowed)

        res = len(words)
        for w in words:
            for c in w:
                if c not in allowed:
                    res -= 1
                    break

        return res

# class Solution:
#     def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
#         # sort allowed as well as words.Take distinct char in words and then match allowed
#         allowed_set = set(allowed)
#         count = 0
#         for word in words:
#             if set(word).issubset(allowed_set):
#                 count += 1
#         return count

# #bruteforce
# class Solution:
#     def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
#         res = 0

#         for w in words:
#             flag = 1
#             for c in w:
#                 if c not in allowed:
#                     flag = 0
#                     break
#             res += flag

#         return res
