class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        db =[0]*len(nums)
        db[0] = nums[0]
        db[1] = max(nums[0],nums[1])
        for i in range(2,len(nums)):
            db[i] = max(db[i-1], db[i-2] + nums[i])
        return db[-1]