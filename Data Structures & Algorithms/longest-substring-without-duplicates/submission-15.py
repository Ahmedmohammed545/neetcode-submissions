class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            for j in range (i, len(s)):
                
                dict[j] =dict.get(j, "")+ (s[j])

        
        print(dict)
            