class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        words = (s1 + ' ' + s2).split()
        count = Counter(words)
        uncommon_words = []
        for word in count:
            if count[word] == 1:
                uncommon_words.append(word)
        return uncommon_words
