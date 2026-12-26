
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <=1:
            return len (s)
        l,r = 0, 1

        n = 1
        st = s[l]
        
        while r < len(s):
            if s[r] not in st[l:r]:
                st += s[r] 
                
            else:
                n = max(n, r-l)
                l+=1
            r+=1
        return n
