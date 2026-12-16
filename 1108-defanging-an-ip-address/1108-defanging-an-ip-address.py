class Solution:
    def defangIPaddr(self, address: str) -> str:
        output=""
        for a in address:
            if a==".":
                output+="[.]"
            else:
                output+=a
        return output