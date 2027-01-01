class Solution:
    

    def encode(self, strs: List[str]) -> str:
        new_strs=[]
        for word in strs:
            new_strs.append(str(len(word))+"#"+word)
        return "".join(new_strs)


    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = s.index("#", i)

            length = int(s[i:j])

        # Extract the word
            word = s[j + 1 : j + 1 + length]
            result.append(word)

        # Move to the next encoded word
            i = j + 1 + length

        return result

