class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}
        for i in range(len(s)):
            for j in range (i, len(s)):
                print(s[j])
                if i in dict:

                    dict[i]+= (s[j])
                else:
                    dict[i] = s[j]
            print()

        
        print(dict)
            