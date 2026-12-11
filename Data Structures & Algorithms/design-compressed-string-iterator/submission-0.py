class StringIterator:

    def __init__(self, compressedString: str):
        self.compressedString = compressedString
        self.index = 0          # points to the next UNPARSED position in compressedString
        self.curr_char = ' '    # the character currently being "expanded"
        self.count = 0          # how many copies of curr_char are still left to return

    def next(self) -> str:
        # If nothing is left (no buffered count AND no unparsed chars), return blank
        if not self.hasNext():
            return ' '

        # hasNext() guarantees count > 0 here (it parses a new group if needed),
        # so we can safely consume one occurrence of curr_char
        self.count -= 1
        return self.curr_char

    def hasNext(self) -> bool:
        # Fast path: we still have leftover copies of the current char buffered
        if self.count > 0:
            return True

        # No buffered copies and no more input to parse -> exhausted
        if self.index >= len(self.compressedString):
            return False

        # Parse the next group: one letter followed by one or more digits
        self.curr_char = self.compressedString[self.index]  # the letter
        self.index += 1

        # Accumulate the number: e.g. "102" -> 1, then 10, then 102
        num = 0
        while self.index < len(self.compressedString) and self.compressedString[self.index].isdigit():
            num = num * 10 + int(self.compressedString[self.index])
            self.index += 1
        self.count = num  # buffer that many copies to return later

        # A new group always has >=1 char (constraint), so there's something to return
        return True


# Your StringIterator object will be instantiated and called as such:
# obj = StringIterator(compressedString)
# param_1 = obj.next()
# param_2 = obj.hasNext()
