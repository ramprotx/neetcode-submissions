class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = []                          # 1. result list to collect matches
        words.sort(key=len)               # 2. sort by length ascending

        for i in range(len(words)):       # 3. for each word (shortest first)
            for j in range(i + 1, len(words)):   # 4. only check longer words
                if words[i] in words[j]:  # 5. is words[i] a substring of words[j]?
                    res.append(words[i])  # 6. yes → record it
                    break                 # 7. stop checking further, avoid dupes

        return res                        # 8. return all collected substrings