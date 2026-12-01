class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab=lcm(a,b)
        lac=lcm(a,c)
        lbc=lcm(b,c)
        labc=lcm(a,b,c)

        def count(x):
            return(
                x//a+x//b+x//c-x//lab-x//lac-x//lbc+x//labc
            )
        
        l,r=1,2*10**9+1
        while l<r:
            mid=l+(r-l)//2
            if count(mid)>=n:
                r=mid
            else:
                l=mid+1
        return r