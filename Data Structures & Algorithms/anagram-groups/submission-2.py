class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        word = {}
        for string in strs:
            key = tuple(sorted(string))
            if key in word:
                word[key].append(string)
            else:
                word[key] = [string]

        return [l for l in word.values()]