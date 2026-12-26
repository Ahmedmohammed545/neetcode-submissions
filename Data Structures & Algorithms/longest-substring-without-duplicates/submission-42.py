
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0, 1

        n = 0
        st = ''
        
        while r < len(s):
            if s[r] not in st:
                st += s[r] 
                print(len(st))
            
            else:
                n = max(n, len(st))
                l+=1
            r+=1
        return n
