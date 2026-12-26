class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        count  = 1
        if len(s) == 0:
            return 0

        dict = []
        for c in s:
            if c not in dict:
                dict.append(c)
                count+= 1
        
        return count 



        