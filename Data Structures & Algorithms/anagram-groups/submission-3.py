class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashMap = {} #sorted(word) -> [angram1,anagram2...]

        for i,s in enumerate(strs):
            sortedS = ''.join(sorted(s)) #converts list to string
            if(sortedS in hashMap):
                hashMap[sortedS].append(s)
            else:
                hashMap[sortedS] = [s]
        
        return list(hashMap.values())
