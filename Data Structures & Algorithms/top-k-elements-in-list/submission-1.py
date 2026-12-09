class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=Counter(nums).most_common()
        L=[]
        for i,j in freq:
            L.append(i)
            if len(L)==k:
                break
        return L