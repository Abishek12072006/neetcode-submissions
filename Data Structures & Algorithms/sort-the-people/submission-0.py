class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        d=dict(zip(heights,names))
        return [d[h] for h in sorted(heights,reverse=True )]