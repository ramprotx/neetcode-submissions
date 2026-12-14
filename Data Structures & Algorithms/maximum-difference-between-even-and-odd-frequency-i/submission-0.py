class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)
        min_even = len(s)
        max_odd = 0
        
        for count in freq.values():
            if count % 2 == 0 and count < min_even:
                min_even = count
            if count % 2 > 0 and count > max_odd:
                max_odd = count
            
        return max_odd - min_even



