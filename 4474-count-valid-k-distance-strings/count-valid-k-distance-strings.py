class Solution(object):
    def countValidStrings(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        ans=1
        mod=10**9+7
        for i in range(k):
            ans=(ans*26) %mod
        i=k
        for j in range(i,n):
            ans=(ans*25)%mod
        return ans%mod