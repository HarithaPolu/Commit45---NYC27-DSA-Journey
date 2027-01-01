# Problem: Maximum Product Subarray
#
# Approach 1: Prefix and Suffix Product
# 1. Initialize prefix and suffix products to 1.
# 2. Traverse the array from left to right for prefix product.
# 3. Simultaneously traverse from right to left for suffix product.
# 4. Reset the product to 1 whenever a zero is encountered.
# 5. Track the maximum product found from both directions.
class Solution:
    def maxProduct(self, nums):
        prefix=1
        suffix=1
        max_prod=float('-inf')
        n=len(nums)
        for i in range(n):
            if prefix==0:
                prefix=1
            if suffix==0:
                suffix=1
            prefix*=nums[i]
            suffix*=nums[n-i-1]
            max_prod=max(max_prod,prefix,suffix)
        return max_prod
        
# Approach 2: Dynamic Programming
# 1. Maintain current_max and current_min products.
# 2. Track both because a negative number can turn the minimum product into the maximum product.
# 3. Swap current_max and current_min when the current element is negative.
# 4. Update current_max and current_min at every step.
# 5. Track the overall maximum product.        
class Solution:
    def maxProduct(nums):
    current_max = nums[0]
    current_min = nums[0]
    global_max = nums[0]

    for i in range(1, len(nums)):
        num = nums[i]

        if num < 0:
            current_max, current_min = current_min, current_max

        current_max = max(num, current_max * num)
        current_min = min(num, current_min * num)

        global_max = max(global_max, current_max)

    return global_max


# Complexity Comparison:
# Approach 1: Time O(n), Space O(1)
# Approach 2: Time O(n), Space O(1)
#
# Key Learning:
# Negative numbers can change the maximum product into
# a minimum product and vice versa.
# Tracking both maximum and minimum products helps
# handle negative numbers correctly.
