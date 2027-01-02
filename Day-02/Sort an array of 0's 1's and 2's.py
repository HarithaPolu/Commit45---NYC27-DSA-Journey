"""
Problem: Sort an Array of 0s, 1s and 2s

Initial Approach:
- Count the occurrences of 0, 1 and 2.
- Overwrite the original array with the required number of 0s, 1s and 2s.
- Time Complexity: O(n)
- Space Complexity: O(1)

Optimized Approach: Dutch National Flag Algorithm
- Use three pointers: low, mid and high.
- Elements before low are 0s.
- Elements between low and mid are 1s.
- Elements after high are 2s.
- Swap elements based on their values and adjust pointers.
- Time Complexity: O(n)
- Space Complexity: O(1)

Key Learning:
The three-pointer technique allows us to sort the array
in a single traversal without using extra arrays.
"""
class Solution:
    def sortZeroOneTwo(self, nums):
        count_0=nums.count(0)
        count_1=nums.count(1)
        count_2=nums.count(2)
        index=0
        for _ in range(count_0):
            nums[index]=0
            index+=1
        for _ in range(count_1):
            nums[index]=1
            index+=1
        for _ in range(count_2):
            nums[index]=2
            index+=1
        return nums
#
class Solution:
    def sortZeroOneTwo(self, nums):
        low=0
        mid=0
        high=len(nums)-1
        while mid<=high:
            if nums[mid]==0:
                nums[low],nums[mid]=nums[mid],nums[low]
                low+=1
                mid+=1
            elif nums[mid]==1:
                mid+=1
            else:
                nums[mid],nums[high]=nums[high],nums[mid]
                high-=1
        return nums
