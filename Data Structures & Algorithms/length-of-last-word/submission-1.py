class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Start i at the last index of s; length counts chars of last word
        i, length = len(s) - 1, 0

        # Skip any trailing spaces so i points at the last real character
        # (relies on the guarantee that at least one word exists)
        while s[i] == ' ':
            i -= 1

        # Walk backward through the last word, counting each letter
        # Stop when i goes below 0 (word starts at index 0) or hits a space
        while i >= 0 and s[i] != ' ':
            i -= 1
            length += 1

        # length now holds the size of the last word
        return length

# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         words = s.split()
#         return len(words[-1] )
# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         return len(s.split().pop())


       

        