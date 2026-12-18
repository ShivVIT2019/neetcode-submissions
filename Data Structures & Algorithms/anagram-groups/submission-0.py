class Solution:
    def groupAnagrams(self,strs):
        groups= {} # we declare in the form of dictionary
        for word in strs:
            key = "".join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())
                    