class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap={}
        freq = [[] for i in range(len(nums)+1)] 
    #index is frequency, size of freq is len(nums)+1 as start at 0
        for n in nums:
            hashmap[n]=1+hashmap.get(n,0) #imp
        
        for num, count in hashmap.items(): #imp
            freq[count].append(num)

        res=[]
        for i in range(len(freq)-1, 0, -1): #imp
            for num in freq[i]: #imp
                res.append(num)
                if len(res)==k:
                    return res



