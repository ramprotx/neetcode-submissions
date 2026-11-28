class Solution:
    def equalDigitFrequency(self, s: str) -> int:
        # Build every suffix of s, e.g. for "abc": ["abc", "bc", "c"],
        # then sort them lexicographically so identical prefixes sit together.
        suffixes = sorted(s[i:] for i in range(len(s)))

        # Tracks the suffix processed on the previous loop iteration.
        # Starts empty so the first suffix shares nothing with it.
        previous = ""

        # Accumulates the count of distinct qualifying substrings.
        answer = 0

        # Process each suffix in sorted order.
        for suffix in suffixes:
            # Number of leading chars this suffix shares with `previous`.
            shared = 0

            # Advance while characters match and we haven't run off either end.
            # Stops at the first mismatch OR when the shorter suffix is exhausted.
            while shared < min(len(previous), len(suffix)) and previous[shared] == suffix[shared]:
                shared += 1
            # Now `suffix[:shared]` is a prefix already counted via `previous`;
            # only prefixes of length > shared are new.

            # Frequency table for digits '0'..'9' for the current suffix's prefixes.
            counts = [0] * 10

            # `distinct` = how many different digits seen so far in this prefix.
            # `largest`  = the maximum frequency among those digits.
            distinct = largest = 0

            # Grow the prefix one char at a time; `length` is the prefix length.
            for length, ch in enumerate(suffix, 1):
                # Convert the character '0'..'9' to an index 0..9.
                digit = ord(ch) - 48

                # A count of 0 means this digit just appeared for the first time.
                if counts[digit] == 0:
                    distinct += 1

                # Increment this digit's frequency in the current prefix.
                counts[digit] += 1

                # Update the maximum digit frequency seen in this prefix.
                largest = max(largest, counts[digit])

                # Qualifying test:
                #   length > shared           -> prefix is new (not a duplicate)
                #   distinct * largest == length -> all present digits occur
                #                                   exactly `largest` times
                # Because if some digit occurred fewer times, the total would
                # be strictly less than distinct * largest.
                if length > shared and distinct * largest == length:
                    answer += 1

            # Remember this suffix for the next iteration's shared-prefix check.
            previous = suffix

        # Return the total number of distinct qualifying substrings.
        return answer