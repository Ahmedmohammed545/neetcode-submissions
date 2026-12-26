class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            for j in range (i, len(s)):
        
                if i in dict and s[i]:
                    if s[j] not in dict[i]:

                        dict[i]+= (s[j])
                else:
                    dict[i] = s[j] 
        
        best = 0
        for n,st in enumerate(dict):
            print(st
            )
            if len(st)>best:
                best = len(str) 
        
        return best
            
            