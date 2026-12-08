class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq= {}
        for n in nums:
            if n in freq:
                freq[n]+=1
            else:
                freq[n]=1
        out = []
        for i in range(k):
            p = max(freq, key=freq.get)
            out.append(p)
            freq.pop(p)
        return out[::-1]