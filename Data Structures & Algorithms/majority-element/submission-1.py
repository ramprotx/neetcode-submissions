class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        for num in nums:
            count = sum(1 for i in nums if i == num)
            if count > n//2:
                return num
    # def majorityElement(self, nums: List[int]) -> int:
    #     n= len(nums)
    #     count = Counter(nums)
    #     for i in nums:
    #         if count[i] > n/2:               
    #             return i
