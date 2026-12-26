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
        
 
        print(dict)
            