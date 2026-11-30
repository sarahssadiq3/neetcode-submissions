class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_anagrams = defaultdict(list)

        for str in strs:
            list_of_frequencies = [0] * 26
            for letter in str:
                freq = ord(letter) - ord("a")
                list_of_frequencies[freq] += 1
            key = tuple(list_of_frequencies)
            group_anagrams[key].append(str)
        return list(group_anagrams.values())