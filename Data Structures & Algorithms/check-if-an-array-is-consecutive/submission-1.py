
class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        return len(set(nums)) == len(nums) and max(nums) - min(nums) + 1 == len(nums)

    # def isConsecutive(self, nums: List[int]) -> bool:
        # nums.sort()
        # for i in range(len(nums) - 1):
        #     if nums[i] + 1 != nums[i+1]:
        #         return False
        # return True