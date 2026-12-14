class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        # Count how many times each character appears in text
        char_count = Counter(text)

        # Required characters to form one instance of "balloon"
        # e.g. Counter({'l': 2, 'o': 2, 'b': 1, 'a': 1, 'n': 1})
        balloon_count = Counter("balloon")

        # Start with an upper bound; will be reduced to the bottleneck ratio
        res = len(text)

        # For each required character, compute how many full balloons it allows:
        # available // needed. Missing chars give 0 (Counter returns 0 for absent keys),
        # which forces res to 0 via min() — meaning no balloons can be formed.
        for ch in balloon_count:
            res = min(res, char_count[ch] // balloon_count[ch])

        return res
    
# class Solution:
#     def maxNumberOfBalloons(self, text: str) -> int:
#         # Only characters in "balon" are relevant to "balloon"
#         # (l and o appear twice but we handle that below)
#         mp = defaultdict(int)

#         # Count only the characters we actually need
#         for c in text:
#             if c in "balon":
#                 mp[c] += 1

#         # "balloon" has 5 distinct chars: b, a, l, o, n
#         # If any one of them is missing, we can't form even one instance
#         if len(mp) < 5:
#             return 0

#         # 'l' and 'o' are each needed TWICE per balloon,
#         # so divide their counts to get how many balloons they can support
#         mp['l'] //= 2
#         mp['o'] //= 2

#         # The answer is the scarcest resource — the character that
#         # limits how many full "balloon" instances we can build
#         return min(mp.values())