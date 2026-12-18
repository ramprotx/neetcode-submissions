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