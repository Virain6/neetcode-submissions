class Solution:
    def isPalindrome(self, s: str) -> bool:
        pntrL = 0
        pntrR = len(s) - 1

        while pntrL < pntrR:
            while pntrL < pntrR and not s[pntrL].isalnum():
                pntrL += 1
            while pntrL < pntrR and not s[pntrR].isalnum():
                pntrR -= 1
            if s[pntrL].lower() != s[pntrR].lower():
                return False 
            
            pntrL += 1
            pntrR -= 1

        return True