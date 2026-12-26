class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
            
        nums = set(nums)
        res = 1

        for n in nums:
            inter_res = 1
            if n - 1 not in nums:
                while n + inter_res in nums:
                    inter_res += 1
                    res = max(res, inter_res)
        
        return res
                    
                    
        
