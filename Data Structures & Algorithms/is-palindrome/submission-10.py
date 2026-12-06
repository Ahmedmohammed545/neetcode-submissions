class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        str = s.lower()
        s = ""

        for st in str:
            if st.isalnum():
                s+= st

        if len(s) <= 1:
            return True

        if s[0] == s[-1]:
            return self.isPalindrome(s[1:-1])
        else: 
            return False
        