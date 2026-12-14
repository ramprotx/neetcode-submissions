class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(' ')
        if len(pattern) != len(words):
            return False
        char_to_word = {}
        word_to_char = {}
        for char, word in zip(pattern, words):
            if char in char_to_word and char_to_word[char] != word:
                return False
            if word in word_to_char and word_to_char[word] != char:
                return False
            char_to_word[char] = word
            word_to_char[word] = char
        return True

# class Solution:
#     def wordPattern(self, pattern: str, s: str) -> bool:
#         charToWord = {}
#         wordToChar = {}
#         words = s.split()

#         if len(pattern) != len(words):
#             return False

#         for i, (c, word) in enumerate(zip(pattern, words)):
#             if charToWord.get(c, 0) != wordToChar.get(word, 0):
#                 return False
#             charToWord[c] = i + 1
#             wordToChar[word] = i + 1

#         return True
# class Solution:
#     def wordPattern(self, pattern: str, s: str) -> bool:
#         words = s.split()
#         if len(pattern) != len(words):
#             return False

#         charToWord = {}

#         for i, (c, w) in enumerate(zip(pattern, words)):
#             if c in charToWord:
#                 if words[charToWord[c]] != w:
#                     return False
#             else:
#                 # iterates atmost 26 times (a - z)
#                 for k in charToWord:
#                     if words[charToWord[k]] == w:
#                         return False
#                 charToWord[c] = i

#         return True