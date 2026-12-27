class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        para_list = list(s)
        dict_p = { ')': '(', ']': '[', '}': '{'}

        if len(s) % 2 == 1:
            return False

        for p in para_list:
            if p not in dict_p.keys():
                stack.append(p)
            else:
                if stack and stack[-1] == dict_p.get(p):
                    stack.pop()
                else:
                    return False
        if stack:
            return False
        return True
