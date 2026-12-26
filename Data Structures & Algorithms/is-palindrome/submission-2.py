class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        str = str.lower()
        if len(s) <= 1:
            return True

        if str[1] == str[-1]:
            return self.isPalindrome(str[1:-1])
        else: 
            return False
        