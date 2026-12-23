class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        max_count=0
        current_count=0
        for i in nums:
            if i==1:
                current_count+=1
            else:
                max_count=max(max_count,current_count)
                current_count=0
        return max(max_count,current_count)
        