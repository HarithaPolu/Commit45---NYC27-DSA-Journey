# Problem: Majority Element-II
#
# Approach 1: Extended Boyer-Moore Voting Algorithm
# 1. Maintain two candidate elements and two counters.
# 2. Traverse the array and update candidates and counters.
# 3. If both candidates differ from the current element
#    and both counters are non-zero, decrease both counters.
# 4. Count the actual occurrences of both candidates.
# 5. Return candidates whose frequency is greater than n/3.
class Solution:
    def majorityElementTwo(self, nums):
        candidate_1=None
        candidate_2=None
        count_1=0
        count_2=0
        for i in nums:
            if i==candidate_1:
                count_1+=1
            elif i==candidate_2:
                count_2+=1
            elif count_1==0:
                candidate_1=i
                count_1=1
            elif count_2==0:
                candidate_2=i
                count_2=1
            else:
                count_1-=1
                count_2-=1
        result=[]
        if nums.count(candidate_1)>len(nums)//3:
            result.append(candidate_1)
        if nums.count(candidate_2)>len(nums)//3:
            result.append(candidate_2)
        return result
            
# Approach 2: Hash Map (Frequency Counting)
# 1. Create a dictionary to store the frequency of each element.
# 2. Traverse the array and update element frequencies.
# 3. Iterate through the dictionary.
# 4. Return elements whose frequency is greater than n/3.
class Solution:
    def majorityElement(nums):
    freq = {}
    result = []

    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    for num, count in freq.items():
        if count > len(nums) / 3:
            result.append(num)

    return result
# Complexity Comparison:
# Approach 1: Time O(n), Space O(n)
# Approach 2: Time O(n), Space O(1)
#
# Key Learning:
# At most two elements can occur more than n/3 times.
# The voting algorithm uses this property to find candidates
# without storing frequencies for every element.

