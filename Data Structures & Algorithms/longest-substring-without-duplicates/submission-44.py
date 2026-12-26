
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        l,r = 0, 1

        n = 0
        st = ''
        
        while r < len(s):
            if s[r] not in st:
                st += s[r] 
                
            
            else:
                n = max(n, len(st))
                l+=1
            r+=1
        return n
