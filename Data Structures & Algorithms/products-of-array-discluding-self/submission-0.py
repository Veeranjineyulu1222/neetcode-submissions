class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        before=[1]*n
        after=[1]*n

        output=[]
        for i in range(1,n):
            before[i]=nums[i-1]*before[i-1]
        for i in range(n-2,-1,-1):
            after[i]=after[i+1]*nums[i+1]
        for i in range(n):
            output.append(after[i]*before[i])
        return output
        
        