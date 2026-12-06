class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        str = s.lower()
        s = ""

        for st in str:
            if st.isalnum():
                s+= st

        l,r = 0, len(s) -1 

        while l < r:
            if s[l]!= s[r]:
                return False
            l+=1  
            r-= 1
            
        return True 