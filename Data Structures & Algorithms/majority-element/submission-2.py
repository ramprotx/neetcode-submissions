class Solution:
    # def majorityElement(self, nums: List[int]) -> int:
    #     n = len(nums)
    #     for num in nums:
    #         count = sum(1 for i in nums if i == num)
    #         if count > n//2:
    #             return num
    
    # def majorityElement(self, nums: List[int]) -> int:
    #     n= len(nums)
    #     count = Counter(nums)
    #     for i in nums:
    #         if count[i] > n/2:               
    #             return i

    def majorityElement(self, nums: List[int]) -> int:
        count = defaultdict(int)
        res = maxCount = 0

        for num in nums:
            count[num] += 1
            if maxCount < count[num]:
                res = num
                maxCount = count[num]
        return res