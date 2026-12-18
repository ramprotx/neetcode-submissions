class Solution:
    def uniqueMorseRepresentations(self, words: List[str]) -> int:
        #same morse code letter  mapping
        hashtable_morsecode = set()
        morse_codes = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        for word in words:
            transformation = "".join(morse_codes[ord(c) - ord('a')] for c in word)
            hashtable_morsecode.add(transformation)
        return len(hashtable_morsecode)




        
