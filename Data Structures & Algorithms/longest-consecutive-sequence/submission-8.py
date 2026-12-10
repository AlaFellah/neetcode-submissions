class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxlength = 0
        print (numSet)
        for n in nums:
            if (n-1) not in numSet:
                length = 1
                num = n+1
                while num in numSet:
                    length += 1 
                    num +=1
                if length > maxlength:
                    maxlength = length    
        return maxlength



