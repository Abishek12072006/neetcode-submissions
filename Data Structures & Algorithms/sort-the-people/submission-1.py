class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        d=dict(zip(heights,names))
        result=[]
        for i in sorted(heights, reverse=True):
            result.append(d[i])
        return result