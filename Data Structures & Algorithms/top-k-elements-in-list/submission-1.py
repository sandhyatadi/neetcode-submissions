class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        freq = [[] for i in range(len(nums)+1)]
        for i in nums:
            map[i] = map.get(i, 0)+1
        for i,f in map.items():
            freq[f].append(i)
        res = []
        for i in range(len(freq)-1, 0, -1):
            for r in freq[i]:
                res.append(r)
                if len(res)==k:
                    return res
        return res
        
       
        

        