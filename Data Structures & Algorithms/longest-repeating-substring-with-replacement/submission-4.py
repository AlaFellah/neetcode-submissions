class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxS = 0
        letter = {}
        for r in range(len(s)):
            letter[s[r]] = letter.get(s[r],0) + 1 
            c = r - l +1 - max(letter.values())
            if c > k:
                letter[s[l]] -= 1
                l +=1
            else:
                maxS = max(r-l+1,maxS)
                print(maxS)
        return maxS        
            
