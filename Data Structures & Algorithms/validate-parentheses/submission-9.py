class Solution:
    def isValid(self, s: str) -> bool:

        if not s:
            return True

        allowed = {'}': '{', \
            "]": "[", \
            ")" : "("}
        stack = []

        for ch in s:

            if stack and ch in allowed:
                if stack[-1] != allowed[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        
        return True if not stack else False
