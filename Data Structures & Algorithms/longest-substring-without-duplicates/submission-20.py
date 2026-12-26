class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_dict = {}

        for i in range(len(s)):
            for j in range(i, len(s)):
                print(s[j])

                if j in char_dict:
                    char_dict[j] += s[j]
                else:
                    char_dict[j] = s[j]

            print()

        print(char_dict)