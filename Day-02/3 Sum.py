"""
Problem: 3Sum

Initial Approach: Brute Force
- Use three nested loops to find combinations of three elements.
- Check whether their sum equals zero.
- Sort each triplet and avoid adding duplicate triplets.
- Time Complexity: O(n^3) (excluding duplicate-checking overhead)
- Space Complexity: Depends on the output and temporary storage.

Optimized Approach: Sorting + Two Pointers
- Sort the input array.
- Fix one element using the first pointer (i).
- Use left and right pointers to find the remaining two elements.
- Move left forward when the sum is smaller than zero.
- Move right backward when the sum is greater than zero.
- Skip duplicate values to generate unique triplets.
- Time Complexity: O(n^2)
- Auxiliary Space Complexity: O(n) for Python sorting.

Key Learning:
Sorting combined with the two-pointer technique reduces
the time complexity from O(n^3) to O(n^2).
Duplicate handling is important to avoid repeated triplets.
"""
class Solution:
    def threeSum(self, nums: list) -> list[list]:
        res=[]
        nums=sorted(nums)
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while left<right:
                if nums[i]+nums[left]+nums[right]==0:
                    res.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left<right and nums[left]==nums[left-1]:
                        left+=1
                    while left<right and nums[right]==nums[right+1]:
                        right-=1
                elif nums[i]+nums[left]+nums[right]>0:
                    right-=1
                else:
                    left+=1
        return res
    
        
 
 
        

