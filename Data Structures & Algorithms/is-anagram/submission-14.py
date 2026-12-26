class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        dict = {} 
        for i in range(len(s)):
            if s[i] in dict:
                dict[s[i]] +=1
            else:
                dict[s[i]] = 1
        print(dict)
        for let in t:
            print(let)
            print(dict[let])
            dict[let] -=1 
        

        return not dict.values()