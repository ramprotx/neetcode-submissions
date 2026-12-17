class Solution:
    def maxScore(self, s: str) -> int:
        # Split score = left_zeros + right_ones
        # right_ones = total_ones - left_ones
        # So score = total_ones + (left_zeros - left_ones)
        # total_ones is constant → maximize (left_zeros - left_ones) over all valid splits.

        zeros = 0   # zeros seen in s[0..i-1]  (left side), later left side s[0..i]
        ones = 0    # ones  seen in s[0..i-1]  (left side), later left side s[0..i]

        # Seed with the first character so the left side is never empty.
        if s[0] == '0':
            zeros += 1
        else:
            ones += 1

        res = float('-inf')  # best (left_zeros - left_ones) so far

        for i in range(1, len(s)):
            # At this point the left side is s[0..i-1], right is s[i..n-1].
            # Both are non-empty (i-1 >= 0 and i <= n-1), so this split is valid.
            res = max(res, zeros - ones)

            # Extend the left side to include s[i] for the next iteration.
            if s[i] == '0':
                zeros += 1
            else:
                ones += 1

        # `ones` now equals total_ones (we counted every '1' in the string).
        return res + ones


# class Solution:
#     def maxScore(self, s: str) -> int:
        
#         max_score = 0
#         left_substring = ""
#         for i in range(len(s) - 1):
#             left_substring += s[i]
#             right_substring = s[i + 1:]
#             zeros_count = 0
#             ones_count = 0
#             for ch in left_substring:
#                 if ch == '0':
#                     zeros_count += 1
            
#             for ch in right_substring:
#                 if ch == '1':
#                     ones_count += 1

#             max_score = max(max_score, zeros_count + ones_count)

#         return max_score
