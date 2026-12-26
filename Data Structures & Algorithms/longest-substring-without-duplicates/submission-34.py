class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            for j in range (i, len(s)):
        
                if i in dict and s[i]:
                    if s[j] not in dict[i]:

                        dict[i]+= (s[j])
                    else:continue
                else:
                    dict[i] = s[j] 
        
        best = 0
        print(dict)
        for k in dict:
            if len(dict[k]) > best:
                best = len(dict[k])
        return best
            
            