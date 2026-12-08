class Solution:
    def reverseDegree(self, s: str) -> int:
        total=0
        for i in range(len(s)):
            total+=(i+1)*(26-(ord(s[i])-ord('a')))
        return total  