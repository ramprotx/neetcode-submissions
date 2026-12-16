class Solution:
    def largestGoodInteger(self, num: str) -> str:
        good_integers = [num[i:i+3] for i in range(len(num) - 2) if num[i] == num[i+1] == num[i+2]]
        return max(good_integers) if good_integers else ""

class Solution:
    def largestGoodInteger(self, num: str) -> str:
        res = -1

        for i in range(len(num) - 2):
            if num[i] == num[i + 1] == num[i + 2]:
                res = max(res, int(num[i]))
        return str(res) * 3 if res != -1 else ""

# class Solution:
#     def largestGoodInteger(self, num: str) -> str:
#         res = "0"

#         for i in range(len(num) - 2):
#             if num[i] == num[i + 1] == num[i + 2]:
#                 res = max(res, num[i : i + 3])

#         return "" if res == "0" else res