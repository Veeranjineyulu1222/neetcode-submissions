class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l=0
        r=len(heights)-1
        Area=0
        output=0
        while l<r:
            Area=min(heights[l],heights[r])*(r-l)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
            output=max(Area,output)
        return output

        