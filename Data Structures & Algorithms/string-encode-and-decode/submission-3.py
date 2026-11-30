class Solution:
    def encode(self, strs: List[str]) -> str:
        ans = ""
        for word in strs:
            ans += str(len(word)) + "#" + word

        return ans

    def decode(self, s: str) -> List[str]:
        ans, i = [], 0
        while i < len(s):
            j = i
            while s[j] != "#":  # find the delimiter for this item
                j += 1
            size = int(s[i:j])  # all digits before '#'
            ans.append(s[j + 1 : j + 1 + size])
            i = j + 1 + size  # jump to the next item's length
        return ans
