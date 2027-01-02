class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {} 
        for el in s:
            count[el] = count.get(el,0) +1 

        
        for el in t: 
            if el not in count or count[el] == 0:
                return False

            else: 
                count[el] -= 1  
        
        for i in count:
            if count[i] != 0: 
                return False
        return True

        