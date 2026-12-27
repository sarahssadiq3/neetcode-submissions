class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        for i in range(0, len(strs[0])):
            for word in strs[1:]:
                if len(word) <= i or strs[0][i] != word[i]:
                    return prefix;
            prefix += strs[0][i]
        return prefix