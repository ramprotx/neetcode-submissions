class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        count = Counter(words[0])
        for word in words[1:]:
            count &= Counter(word)
        return list(count.elements())



# class Solution:
#     def commonChars(self, words: List[str]) -> List[str]:
#         cnt = Counter(words[0])

#         for w in words:
#             cur_cnt = Counter(w)
#             for c in cnt:
#                 cnt[c] = min(cnt[c], cur_cnt[c])

#         res = []
#         for c in cnt:
#             for i in range(cnt[c]):
#                 res.append(c)

#         return res