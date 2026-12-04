class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += str(len(word)) + "#" + word

        # print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        n = len(s)

        i, j = 0, 0

        while j < n:
            while j < n and s[j] != "#":
                j += 1
            size = int(s[i:j])
            j += 1
            decoded.append(s[j: j + size])
            # print(i, s[i], size)
            i = j + size
            j = j + size

        return decoded