class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1
        while i < j:
            if not s[j].isalpha() and not s[j].isalnum():
                j-=1
            elif not s[i].isalpha() and not s[i].isalnum():
                i+=1
            else:
                if s[i].upper() != s[j].upper():
                    return False
                j-=1
                i+=1
        return True    
            