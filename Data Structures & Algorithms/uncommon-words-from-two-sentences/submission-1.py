class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        words = (s1 + ' ' + s2).split()
        count = Counter(words)
        uncommon_words = []
        for word in count:
            if count[word] == 1:
                uncommon_words.append(word)
        return uncommon_words

# class Solution:
#     def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
#         count = defaultdict(int)
#         for w in s1.split(" ") + s2.split(" "):
#             count[w] += 1

#         res = []
#         for w, cnt in count.items():
#             if cnt == 1:
#                 res.append(w)
#         return res

# class Solution:
#     def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
#         return [w for w, cnt in Counter(s1.split(" ") + s2.split(" ")).items() if cnt == 1]
