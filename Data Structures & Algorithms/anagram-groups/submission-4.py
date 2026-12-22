class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        tracker = defaultdict(list)

        for s in strs:

            idx = [0]*26
            for ch in s:
                ch = ch.lower()
                idx[ord(ch) - ord('a')] += 1
            
            tracker[tuple(idx)].append(s)
        
        return list(tracker.values())
        
        