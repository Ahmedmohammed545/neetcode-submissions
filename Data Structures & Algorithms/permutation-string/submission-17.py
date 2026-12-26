class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        org = {}
        for i in s1:
            org[i] = org.get(i,0) + 1 
        
        org1 = org.copy()
     
        
        l = 0 
        print(org)
        for i in range(len(s2)):
                  
            if s2[i] not in org: 
                org = org1.copy()
                l+=1 
                continue

            if org[s2[i]] == 0:
                continue
            
            org[s2[i]] -= 1

            print(org)

            if all(x == 0 for x in org.values()):
                return True
    

        return False