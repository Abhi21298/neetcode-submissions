class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        if not s:
            return 0
        
        res, r, l = 0, 0, 0
        tracker = list()

        while r < len(s):

            while s[r] in tracker and l < r:
                tracker.pop(0)
                l += 1
            
            tracker.append(s[r])
            res = max(res, r - l + 1)
            r += 1
        
        return res


