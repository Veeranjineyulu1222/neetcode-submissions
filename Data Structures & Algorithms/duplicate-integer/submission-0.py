class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        initial_length=len(nums)

        set_nums=set(nums)
        final_len=len(set_nums)

        if initial_length==final_len:
            return False
        else:
            return True
        