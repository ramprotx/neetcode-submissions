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
