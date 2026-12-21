class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n=len(s1)
        m=len(s2)

        @cache
        def partitions(s):
            res={int(s)}
            for i in range(1,len(s)):
                for x in partitions(s[:i]):
                    for y in partitions(s[i:]):
                        res.add(x+y)
            return res
        
        @cache
        def dp(i,j,bal):
            if i==n and j==m:
                return bal==0
            if i<n and s1[i].isdigit():
                ii=i
                while ii<n and s1[ii].isdigit():ii+=1
                for x in partitions(s1[i:ii]):
                    if dp(ii,j,bal-x):return True
            elif j<m and s2[j].isdigit():
                jj=j
                while jj<m and s2[jj].isdigit():jj+=1
                for x in partitions(s2[j:jj]):
                    if dp(i,jj,bal+x):
                        return True
            elif bal==0:
                if i<n and j<m and s1[i]==s2[j]:
                    return dp(i+1,j+1,0)
            elif bal>0:
                if i<n:
                    return dp(i+1,j,bal-1)
            elif bal<0:
                if j<m:
                    return dp(i,j+1,bal+1)
            return False
        return dp(0,0,0)