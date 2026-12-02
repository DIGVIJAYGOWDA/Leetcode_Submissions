class UF:
    def __init__(self,n):
        self.par={i:i for i in range(n)}

    def find(self,x):
        if x!=self.par[x]:
            self.par[x]=self.find(self.par[x])
        return self.par[x]

    def union(self,a,b):
        pa=self.find(a)
        pb=self.find(b)
        self.par[pa]=pb

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n=len(s)
        uf=UF(n)
        for a,b in pairs: uf.union(a,b)
        res=[]
        mp=defaultdict(list)

        for i in range(n):mp[uf.find(i)].append(s[i])
        for k in mp:mp[k].sort(reverse=True)
        for i in range(n):res.append(mp[uf.find(i)].pop())
        return"".join(res)