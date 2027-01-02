class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
        cand1=cand2=0
        cnt1=cnt2=0
        for i in range(len(nums)):
            if cnt1==0 and nums[i]!=cand2:
                cand1=nums[i]
                cnt1=1
            elif cnt2==0 and nums[i]!=cand1:
                cand2=nums[i]
                cnt2=1
            elif nums[i]==cand1:
                cnt1+=1
            elif nums[i]==cand2:
                cnt2+=1
            else:
                cnt1-=1
                cnt2-=1
        cnt1=cnt2=0
        res=[]
        threshold=len(nums)//3
        for num in nums:
            if num==cand1:
                cnt1+=1
            elif num==cand2:
                cnt2+=1
        
        if cnt1>threshold:
            res.append(cand1)
        if cnt2>threshold:
            res.append(cand2)
        return res
