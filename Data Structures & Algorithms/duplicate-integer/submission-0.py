class Solution:
    def hasDuplicate(self, nums):
        seen = set()            # empty set to remember numbers
        for x in nums:          # look at each number once
            if x in seen:       # seen it before?
                return True     # duplicate found
            seen.add(x)         # first time, so remember it
        return False            # loop finished, no duplicates