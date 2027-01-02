class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans=max(nums)
        segment = []
        for num in nums:
            if num == 0:
                if segment:
                    ans = max(ans, self.solve(segment))
                    segment = []
            else:
                segment.append(num)

        if segment:
            ans = max(ans, self.solve(segment))

        return ans

    def solve(self,sub):
        if len(sub)==1:
            return sub[0]

        cnt=0
        res=[]
        a=-1
        b=-1
        for i in range(len(sub)):
            if sub[i]<0:
                if a==-1:
                    a=i
                b=i
                cnt+=1  

        pr=1
        pr2=1    
        if cnt%2==0:
            for num in sub:
                pr=pr*num
            return pr
        else:
            for i in range(b):
                pr=pr*sub[i]
            for j in range(a+1,len(sub)):
                pr2=pr2*sub[j]
            return max(pr,pr2)
            
    