class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            for j in range (i, len(s)):
                print(s[j])
                
                dict[j] =dict.get(j, "")+ (s[j])
            print()

        
        print(dict)
            