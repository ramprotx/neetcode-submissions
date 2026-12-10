class Solution:
    def stringShift(self, s: str, shift: List[List[int]]) -> str:
        left_shifts = 0  # net rotation: positive = left, negative = right
        for direction, amount in shift:  # each op is [direction, amount]
            if direction == 1:           # right shift == negative left shift
                amount = -amount
            left_shifts += amount        # accumulate net left shift

        left_shifts %= len(s)            # wrap around; also normalizes negatives to non-negative
        s = s[left_shifts:] + s[:left_shifts]  # rotate: suffix first, prefix wraps to end
        return s                         # final rotated string