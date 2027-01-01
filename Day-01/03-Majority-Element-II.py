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
            

