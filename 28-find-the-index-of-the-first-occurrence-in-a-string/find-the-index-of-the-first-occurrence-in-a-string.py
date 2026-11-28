class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle not in haystack:
            return -1
        
        if needle=="":
            return 0
        
        for i in range(len(haystack)-len(needle)+1):
            for j in range(len(needle)):
                if needle[j]!=haystack[i+j]:
                    break
            else:
                return i
    
        return -1