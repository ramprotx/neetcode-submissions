class Solution:
    def minOperations(self, s: str) -> int:
        # odd position ,even position ,lets check both 0 and 1
        # number of 0 in odd position ,number of 0 in even position,same for 1 
        # whichever is greater in count .For ex 1 in even is greater than odd then how many even positions not having 1 is the count ,same for 0
        even_zero, even_one,  odd_zero, odd_one =0, 0, 0, 0
        for i in range(len(s)):
            if i % 2 == 0:
                if s[i] == '0':
                    even_zero += 1
                else:
                    even_one += 1
            else:
                if s[i] == '0':
                    odd_zero += 1
                else:
                    odd_one += 1
        
        # Pattern 1: starts with '0' (0 at even, 1 at odd) -> ops needed = even_one + odd_zero
        # Pattern 2: starts with '1' (1 at even, 0 at odd) -> ops needed = even_zero + odd_one
        return min(even_one + odd_zero, even_zero + odd_one)

# class Solution:
#     def minOperations(self, s: str) -> int:
#         count = 0

#         for i in range(len(s)):
#             if i % 2 == 0:
#                 count += 1 if s[i] == '0' else 0
#             else:
#                 count += 1 if s[i] == '1' else 0

#         return min(count, len(s) - count)

# class Solution:
#     def minOperations(self, s: str) -> int:
#         cur = cnt1 = 0
#         for c in s:
#             if int(c) != cur:
#                 cnt1 += 1
#             cur ^= 1

#         cur = 1
#         cnt2 = 0
#         for c in s:
#             if int(c) != cur:
#                 cnt2 += 1
#             cur ^= 1

#         return min(cnt1, cnt2)
