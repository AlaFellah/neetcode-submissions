class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        anagram = {}
        for i in range (len(s)):
            if s[i] in anagram:
                anagram[s[i]] += 1
            else:
                anagram[s[i]] = 1
            if t[i] in anagram:
                anagram[t[i]]-=1
            else:
                anagram[t[i]] = -1
        
        for value in anagram.values():
            if value != 0 :
                return False

        return True