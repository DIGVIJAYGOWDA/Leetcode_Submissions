class Solution:
    def replaceDigits(self, s: str) -> str:
        #Convert string into list

        chars=list(s)

        for i in range(1,len(chars),2):
            shift=int(chars[i])
            prev_char=chars[i-1]

            chars[i]=chr(ord(prev_char)+shift)
        
        return "".join(chars)