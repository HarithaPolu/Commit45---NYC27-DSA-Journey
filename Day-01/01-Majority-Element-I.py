# Problem: Majority Element-I
#
# Approach-1:
# 1. Use a set to identify unique elements in the array.
# 2. Iterate through each unique element.
# 3. Count its occurrences in the original array.
# 4. Return the element whose frequency is greater than n/2.
#
# Time Complexity: O(n^2)
# Space Complexity: O(n)
class Solution:
    def majorityElement(self, nums):
        candidate=None
        count=0
        for num in nums:
            if count==0:
                candidate=num
            if num==candidate:
                count+=1
            else:
                count-=1
        if nums.count(candidate) > len(nums) // 2:
            return candidate


# Approach-2:
# 1. Find all unique elements in the array.
# 2. Count how many times each unique element occurs.
# 3. Return the element whose frequency is greater than n/2.
#
# Time Complexity: O(n^2)
# Space Complexity: O(n) for storing unique elements.
class Solution:
    def majorityElement(nums):
    unique = list(set(nums))

    for i in unique:
        count = 0

        for j in nums:
            if i == j:
                count += 1

        if count > len(nums) / 2:
            return i


nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]

print(majorityElement(nums))



        
        
     

        
