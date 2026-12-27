class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ""

        if(len(strs) == 0):
            return strs[0]

        first = strs[0]
        for i in range(0, len(first)):
            for word in range(1, len(strs)):
                if len(strs[word]) <= i or first[i] != strs[word][i]:
                    return prefix;
            prefix += first[i]
        return prefix