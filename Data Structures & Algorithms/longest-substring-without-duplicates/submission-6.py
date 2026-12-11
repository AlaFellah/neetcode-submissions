class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sSet = set()
        longS = 0 
        l = 0
        for  r in range(len(s)):
            while s[r] in sSet:
                sSet.remove(s[l])
                l+= 1

            
            sSet.add(s[r])    
            longS = max (longS, r-l+1)
        return longS