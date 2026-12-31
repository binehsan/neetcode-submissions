class Solution:

    def encode(self, strs: List[str]) -> str:
        toret = ""

        for word in strs:
            length = len(word)
            toret = toret + str(length) + "###" + word
        
        return toret

    def decode(self, s: str) -> List[str]:
        x = 0
        words = []
        while x != len(s):
            num = ""
            while s[x] != "#":
                num += s[x]
                x += 1
            val = int(num)
            x += 3

            word = ""
            for i in range(x, x+val):
                word += s[x]
                x += 1
            words.append(word)

        return words