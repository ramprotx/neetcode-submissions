class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        longest = 0
        has_odd = False
        
        for count in counts.values():
            if count % 2 == 0:
                longest += count
            else:
                longest += count - 1
                has_odd = True
                
        if has_odd:
            longest += 1
            
        return longest