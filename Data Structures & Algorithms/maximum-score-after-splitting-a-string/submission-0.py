class Solution:
    def maxScore(self, s: str) -> int:
        # use two pointer
        # left, right = 0 , 0
        # n = len(s)
        # left_substring = ""
        # right_substring = ""

        # while (left < n):

        max_score = 0
        left_substring = ""
        for i in range(len(s) - 1):
            left_substring += s[i]
            right_substring = s[i + 1:]
            zeros_count = 0
            ones_count = 0
            for ch in left_substring:
                if ch == '0':
                    zeros_count += 1
            
            for ch in right_substring:
                if ch == '1':
                    ones_count += 1

            max_score = max(max_score, zeros_count + ones_count)

        return max_score
