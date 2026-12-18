class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        #get the count of char in each word then match it 
        count = Counter()
        for i in words:
            count += Counter(i)

        n = len(words)
        for val in count.values():
            if val % n != 0:
                return False
        return True

# class Solution:
#     def makeEqual(self, words: List[str]) -> bool:
#         freq = [0] * 26
#         flag = 0
#         n = len(words)

#         for w in words:
#             for c in w:
#                 i = ord(c) - ord('a')
#                 if freq[i] != 0:
#                     freq[i] += 1
#                     if freq[i] % n == 0:
#                         flag += 1
#                 else:
#                     freq[i] += 1
#                     if freq[i] % n != 0:
#                         flag -= 1
#                 freq[i] %= n

#         return flag == 0

# class Solution:
#     def makeEqual(self, words: List[str]) -> bool:
#         char_cnt = defaultdict(int)

#         for w in words:
#             for c in w:
#                 char_cnt[c] += 1

#         for c in char_cnt:
#             if char_cnt[c] % len(words):
#                 return False
#         return True
