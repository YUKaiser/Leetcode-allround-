class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxi=nums[0]
        num=0
        for i in range(len(nums)):
            num+=nums[i]
            maxi=max(num,maxi)
            if num<0:
                num=0
            #if num>0:
                #maxi=max(num,maxi)
            #else:
                
                #num=0
                #maxi=nums[i]
        return maxi
