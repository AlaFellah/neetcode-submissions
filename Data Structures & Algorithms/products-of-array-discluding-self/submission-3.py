class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        postfix = []
        pre = 1
        post = 1
        j = len(nums)-1
        for i in range(len(nums)):
            prefix.append(pre)
            pre = pre * nums[i]
            postfix.append(post)
            post = post * nums[j-i]

        postfix = postfix[::-1]  
        for i in range(len(nums)):
            nums[i] = postfix[i]*prefix[i]
        return nums   