class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        dic = {} 
        for i in range(len(s)):
            if s[i] in dic:
                dic[s[i]] +=1
            else:
                dic[s[i]] = 1

        for let in t:
            if let not in dic:
                return False
            dic[let]-=1
        
        return all(value ==0 for value in dic.values())