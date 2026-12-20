class Solution:
    def topKFrequent(self, nums,k):
        count = {}
        for x in nums:
            count[x] = count.get(x,0) + 1
        sort = sorted(count,key = count.get,reverse = True)
        return sort[:k]
        