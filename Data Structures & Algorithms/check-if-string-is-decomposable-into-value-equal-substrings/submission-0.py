class Solution:
    def isDecomposable(self, s: str) -> bool:

        pairs = 0          # counts groups whose length % 3 == 2 (need a length-2 chunk)
        i = 0
        while i < len(s):
            # --- find the run of identical digits starting at i ---
            j = i + 1
            while j < len(s) and s[j] == s[i]:
                j += 1
            run = j - i    # length of this block of same digit

            # --- a block can only be split into 3s (plus at most one 2) ---
            remainder = run % 3
            if remainder == 1:
                # e.g. run = 4, 7, ... -> can't be made of 3s and 2s
                return False
            if remainder == 2:
                # e.g. run = 5, 8 -> needs exactly one length-2 chunk
                pairs += 1

            # --- jump to the next block ---
            i = j

        # --- exactly one block must require a length-2 substring ---
        return pairs == 1
        


            

