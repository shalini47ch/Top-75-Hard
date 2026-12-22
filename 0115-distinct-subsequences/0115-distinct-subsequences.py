class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        #here we need to return the no of distinct subsequence of s equals to t
        #use recursion+memo to solve this 
        m=len(s)
        n=len(t)
        dp=[[-1 for i in range(n+1)]for j in range(m+1)]
        return self.helper(m-1,n-1,s,t,m,n,dp)

    def helper(self,ind1,ind2,s1,s2,m,n,dp):
        #s1 is s and s2 is t
        if(ind2<0):
            return 1
        if(ind1<0):
            return 0
        if(dp[ind1][ind2]!=-1):
            return dp[ind1][ind2]
        if(s1[ind1]==s2[ind2]):
            ele1=self.helper(ind1-1,ind2-1,s1,s2,m,n,dp)
            ele2=self.helper(ind1-1,ind2,s1,s2,m,n,dp)
            dp[ind1][ind2]=ele1+ele2
            return dp[ind1][ind2]
        else:
            dp[ind1][ind2]=self.helper(ind1-1,ind2,s1,s2,m,n,dp)
            return dp[ind1][ind2]
       