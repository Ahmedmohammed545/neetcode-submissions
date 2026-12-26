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
        print(dic)
        for let in t:
            print(let)
            dic[let]-=1
        
        return all(value ==0 for value in dic.values())