class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        source = word1
        destination = word2
        sourceCount = -1
        destinationCount = -1
        res = float('inf')
        for i, word in enumerate(wordsDict):
            if word == source:
                sourceCount = i
            if word == destination:
                destinationCount = i
            if sourceCount != -1 and destinationCount != -1:
                res = min(res, abs(destinationCount - sourceCount))
        return res

# class Solution:
#     def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
#         n = len(wordsDict)
#         res = n
#         for i in range(n):
#             if wordsDict[i] == word1:
#                 for j in range(n):
#                     if wordsDict[j] == word2:
#                         res = min(res, abs(i - j))
#         return res

# class Solution:
#     def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
#         idx1, idx2 = [], []
#         for i, word in enumerate(wordsDict):
#             if word == word1:
#                 idx1.append(i)
#             elif word == word2:
#                 idx2.append(i)

#         res = len(wordsDict)
#         i = j = 0
#         while i < len(idx1) and j < len(idx2):
#             res = min(res, abs(idx1[i] - idx2[j]))
#             if idx1[i] < idx2[j]:
#                 i += 1
#             else:
#                 j += 1
#         return res