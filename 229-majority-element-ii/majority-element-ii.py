class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        res=[]
        dicta={}
        k=set(nums)
        for i in range(len(nums)):
            dicta[nums[i]]=dicta.get(nums[i],0)+1
        a=len(nums)//3
        for num in k:
            if dicta[num]>a:
                res.append(num)
        return res

