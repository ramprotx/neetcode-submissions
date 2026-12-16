class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count_rnote = Counter(ransomNote)
        count_magazine = Counter(magazine)
        for i in count_rnote:
            if count_magazine[i] < count_rnote[i]:
                return False
        return True

# class Solution:
#     def canConstruct(self, ransomNote: str, magazine: str) -> bool:
#         count = [0] * 26
#         for c in magazine:
#             count[ord(c) - ord('a')] += 1

#         for c in ransomNote:
#             count[ord(c) - ord('a')] -= 1
#             if count[ord(c) - ord('a')] < 0:
#                 return False

#         return True


        