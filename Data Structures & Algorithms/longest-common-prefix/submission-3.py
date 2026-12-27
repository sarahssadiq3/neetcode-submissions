class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        if(len(strs) == 0):
            return strs[0]

        for i in range(0, len(strs[0])):
            for word in range(1, len(strs)):
                if len(strs[word]) <= i or strs[0][i] != strs[word][i]:
                    return prefix;
            prefix += strs[0][i]
        return prefix