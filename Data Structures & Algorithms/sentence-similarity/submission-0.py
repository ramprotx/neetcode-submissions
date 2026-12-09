# class Solution:
#     def areSentencesSimilar(self, sentence1: List[str], sentence2: List[str], similarPairs: List[List[str]]) -> bool:
#         if len(sentence1) != len(sentence2):
#             return False
#         pairs = {(w1, w2) for w1, w2 in similarPairs} | {(w2, w1) for w1, w2 in similarPairs}
#         for i in range(len(sentence1)):
#             w1, w2 = sentence1[i], sentence2[i]
#             if w1 != w2 and (w1, w2) not in pairs:
#                 return False
#         return True

class Solution(object):
    def areSentencesSimilar(self, sentence1, sentence2, similarPairs):
        if len(sentence1) != len(sentence2):
            return False

        wordToSimilarWords = defaultdict(set)

        for word1, word2 in similarPairs:
            wordToSimilarWords[word1].add(word2)
            wordToSimilarWords[word2].add(word1)

        for i in range(len(sentence1)):
            if sentence1[i] == sentence2[i] or sentence2[i] in wordToSimilarWords[sentence1[i]]:
                continue
            return False

        return True