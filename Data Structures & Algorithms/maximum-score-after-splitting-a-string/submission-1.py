class Solution:
    def maxScore(self, s: str) -> int:
        # res = Max of all (left_zeros + right_ones)
        # res = Max of all (left_zeros + (total_ones - left_ones))
        # res = total_ones (constant) + Max of all (left_zeros - left_ones)

        zeros = 0
        ones = 0

        if s[0] == '0':
            zeros += 1
        else:
            ones += 1

        res = float('-inf')
        for i in range(1, len(s)):
            res = max(res, zeros - ones)
            if s[i] == '0':
                zeros += 1
            else:
                ones += 1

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
