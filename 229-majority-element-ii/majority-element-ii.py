class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res=[]
        dicta={}
        a=len(nums)//3
        for i in range(len(nums)):
            dicta[nums[i]]=dicta.get(nums[i],0)+1
            if dicta[nums[i]]>a and nums[i] not in res:
                res.append(nums[i])
        
      
        return res

