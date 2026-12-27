class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dict_p = { ')': '(', ']': '[', '}': '{'}

        if len(s) % 2 == 1:
            return False

        for p in s:
            if p not in dict_p:
                stack.append(p)
            else:
                if stack and stack[-1] == dict_p.get(p):
                    stack.pop()
                else:
                    return False
        return not stack
