class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        new_nums=set(nums)
        maxcount=0 

        for num in new_nums:

            if num-1 not in new_nums:
                count=1
                current=num

                while current+1 in new_nums:
                    count+=1
                    current+=1
                maxcount=max(count,maxcount)
        return maxcount 
        