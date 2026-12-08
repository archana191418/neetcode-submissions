class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={} 
        result=[]
        for num in nums:
            if num not in freq:
                freq[num]=1
            else:
                freq[num]+=1
        sorted_nums=sorted(freq,key=freq.get,reverse=True)
        return sorted_nums[:k]

        