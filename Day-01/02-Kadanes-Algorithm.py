class Solution:
    def maxSubArray(self, nums):
        current_max=nums[0]
        global_max=nums[0]
        for i in nums:
            
            current_max=max(nums[i],current_sum+nums[i])
            global_max=max(current_max,global_max)
        return global_max


        
