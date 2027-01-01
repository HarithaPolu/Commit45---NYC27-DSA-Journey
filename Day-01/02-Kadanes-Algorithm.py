# Approach 1: Dynamic Programming Approach
# 1. Initialize current_sum and max_sum with the first element.
# 2. For each remaining element, decide whether to:
#    - Start a new subarray.
#    - Extend the existing subarray.
# 3. Update the maximum sum whenever a larger value is found.

class Solution:
    def maxSubArray(self, nums):
        current_max=nums[0]
        global_max=nums[0]
        for i in nums:
            
            current_max=max(nums[i],current_sum+nums[i])
            global_max=max(current_max,global_max)
        return global_max

# Approach 2: Reset-Based Approach
# 1. Initialize current_max to 0 and global_max to negative infinity.
# 2. Traverse the array.
# 3. If the current sum becomes negative, reset it to 0.
# 4. Add the current element to the running sum.
# 5. Update global_max whenever a larger sum is found.
# 
# Complexity Comparison:
# Approach 1: Time O(n), Space O(1)
# Approach 2: Time O(n), Space O(1)
#
# Key Learning:
# A negative running sum can be discarded because it reduces
# the sum of any subarray that extends it.      
class Solution:
    def maxSubArray(nums):
    current_max = 0
    global_max = float('-inf')

    for num in nums:
        if current_max < 0:
            current_max = 0

        current_max += num

        global_max = max(global_max, current_max)

    return global_max


