class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq= {}
        count =  [[] for _ in range(len(nums) +1)]
        for n in nums:
            if n in freq:
                freq[n]+=1
            else:
                freq[n]=1
        for n, i in freq.items():
            count[i].append(n)
        out = []
        i = len(count) - 1
        while k:
            for n in count[i]:
                out.append(n)
                k -= 1
                if k == 0:
                    return out
            i -= 1          
        return out