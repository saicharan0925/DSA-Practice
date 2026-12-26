class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = {}
        for word in strs:
            keys = ''.join(sorted(word))

            if keys in group :
                group[keys].append(word)
            else:
                group[keys]=[word]

        return list(group.values())

