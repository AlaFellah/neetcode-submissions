class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range (len(nums)):
            num = target - nums[i]
            print (num)
            if num in nums[i+1:]:
                j = nums[i+1:].index(num)
                if j != -1:
                    return [i,j+i+1]