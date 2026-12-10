# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#         if len(s) % 2 == 1 :
#             return True
#         else:
#             return False

# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#             charCount = {}
#             for i in range(len(s)):
#                 if s[i] not in charCount:
#                     charCount[s[i]] = 1
#                 else:
#                     charCount[s[i]] += 1
#                     #have to find whther one char is odd
#             odd_count = 0
#             for i in charCount:
#                 if charCount[i] % 2 != 0:
#                     odd_count += 1
#             return odd_count <= 1

# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#         count = 0
#         for i in range(128):  # For all ASCII characters
#             if count > 1:
#                 break
#             ct = 0
#             for j in range(len(s)):
#                 if s[j] == chr(i):  # Comparing with ASCII character
#                     ct += 1
#             count += ct % 2
#         return count <= 1

# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#         from collections import Counter

#         count = Counter(s)
#         odds = sum(val % 2 for val in count.values())
#         return odds <= 1

# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#         map = [0] * 128
#         for ch in s:
#             map[ord(ch)] += 1
#         count = 0
#         for c in map:
#             if c % 2:
#                 count += 1
#         return count <= 1

class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        map = [0] * 128
        count = 0
        for i in range(len(s)):
            map[ord(s[i])] += 1
            if map[ord(s[i])] % 2 == 0:
                count -= 1
            else:
                count += 1
        return count <= 1

# class Solution:
#     def canPermutePalindrome(self, s: str) -> bool:
#         chars = set()
#         for c in s:
#             if c in chars:
#                 chars.remove(c)
#             else:
#                 chars.add(c)
#         return len(chars) <= 1