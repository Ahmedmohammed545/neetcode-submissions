class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            dict[i] = dict.get(i, "") + s[i] 
        
        print(dict)
            