class Solution:
    def removeVowels(self, s: str) -> str:
        vowels ={'a','e','i','o','u'}
        out=""
        for i in range(len(s)):
            if s[i] not in vowels:
                out += s[i]
        return out
