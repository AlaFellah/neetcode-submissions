class Solution:
    def isValid(self, s: str) -> bool:
        p ={
            '(':')',
            '{':'}',
            '[':']'
        }
        stack = []
        for n in s:
            if n not in p:
                if not stack or p[stack[-1]] != n:
                    return False
                stack.pop()
            else:
                stack.append(n)
        return not stack   