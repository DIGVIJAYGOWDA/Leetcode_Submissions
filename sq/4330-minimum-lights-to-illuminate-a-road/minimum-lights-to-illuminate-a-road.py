from typing import List
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)

        for i,v in enumerate(lights):
            if v>0:
                left=max(0,i-v)
                right=min(n-1,i+v)
                diff[left]+=1
                diff[right+1]-=1
            
        curr_coverage=0
        dark_len=0
        added_bulbs=0

        for i in range(n):
            curr_coverage+=diff[i]
            if curr_coverage==0:
                dark_len+=1
            else:
                if dark_len>0:
                    added_bulbs+=(dark_len+2)//3
                    dark_len=0
        
        if dark_len>0:
            added_bulbs+=(dark_len+2)//3
        
        return added_bulbs